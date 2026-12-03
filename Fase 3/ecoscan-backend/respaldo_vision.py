"""Respaldo opcional de vision por API multimodal externa.

El modelo local (YOLO11n) sigue siendo la primera y unica fuente de verdad
mientras el respaldo este apagado. Cuando se configura una API compatible con
OpenAI Chat Completions, `/predict` la consulta solo si el modelo local no
detecta nada o si su mejor deteccion queda por debajo de `UMBRAL_RESPALDO`.

Decisiones de diseno:

* **Apagado por defecto.** Sin `FALLBACK_VISION_API_KEY` y
  `FALLBACK_VISION_MODEL` no se envia ninguna imagen a terceros.
* **Sin dependencias nuevas.** Se usa `urllib.request` de la biblioteca
  estandar; no se agrega un cliente HTTP al contenedor.
* **Proveedor intercambiable.** Cualquier endpoint compatible con
  `POST {base}/chat/completions` y contenido multimodal `image_url`
  (OpenAI, Azure OpenAI, OpenRouter, Groq, Gemini compatible, etc.).
* **La clave nunca se registra.** Solo se informa el host y el modelo.
* **Circuit breaker y cuota.** Si el proveedor falla repetidamente se deja de
  llamar durante un enfriamiento; ademas hay un maximo de llamadas por minuto
  para controlar costo y latencia. El endpoint `/predict` debe responder en
  menos de 10 s (limite del frontend), por eso el timeout se acota a 8 s.
"""

from __future__ import annotations

import base64
import io
import json
import os
import re
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from dataclasses import dataclass
from typing import Optional

from PIL import Image

CLASES_VALIDAS = ("Aluminio", "Carton", "Plastico")
_MAX_RESPUESTA = 64 * 1024
_MAX_LADO_IMAGEN = 1024
_TIMEOUT_MAXIMO = 8.0
_UMBRAL_POR_DEFECTO = 0.6
_MAX_LLAMADAS_POR_DEFECTO = 6

_PROMPT = """Analiza la imagen y clasifica el residuo principal en una de estas clases exactas:
Aluminio, Carton, Plastico, Otro, Ninguno.

Devuelve SOLO un objeto JSON valido, sin markdown ni texto adicional:
{"clase":"Aluminio","confianza":0.0,"motivo":"..."}

Reglas:
- "Aluminio": latas, bandejas o papel aluminio.
- "Carton": cajas y carton corrugado; no incluyas papel higienico ni tetra pak.
- "Plastico": botellas PET, envases y plasticos rigidos.
- "Otro": vidrio, tetra pak, organico, electronico o cualquier residuo que no sea de las tres clases.
- "Ninguno": no se ve un residuo.
- Si hay varios objetos, elige el mas grande y centrado.
- "confianza" entre 0 y 1, calibrada; si dudas, baja la confianza.
- "motivo" en maximo 20 palabras, sin datos personales.
"""

# Alias normalizados (minusculas, sin tildes) para aceptar variantes del proveedor.
_ALIAS = {
    "aluminio": "Aluminio",
    "aluminium": "Aluminio",
    "aluminum": "Aluminio",
    "lata": "Aluminio",
    "latas": "Aluminio",
    "metal": "Aluminio",
    "can": "Aluminio",
    "carton": "Carton",
    "cardboard": "Carton",
    "paper": "Carton",
    "papel": "Carton",
    "plastico": "Plastico",
    "plastic": "Plastico",
    "pet": "Plastico",
    "botella": "Plastico",
    "botellas": "Plastico",
    "hdpe": "Plastico",
}
_NO_CLASES = {
    "otro", "otros", "otra", "ninguno", "ninguna", "no reciclable",
    "fondo", "desconocido", "ningun residuo", "sin residuo",
}


def _entorno(nombre: str, defecto: str = "") -> str:
    return (os.getenv(nombre) or defecto).strip()


def _booleano(texto: str, defecto: bool = False) -> bool:
    valor = (texto or "").strip().lower()
    if valor in {"1", "true", "si", "sí", "yes", "on", "auto"}:
        return True
    if valor in {"0", "false", "no", "off", "nunca"}:
        return False
    return defecto


def _flotante(nombre: str, defecto: float, minimo: float, maximo: float) -> float:
    try:
        valor = float(_entorno(nombre, str(defecto)) or defecto)
    except ValueError:
        return defecto
    return min(max(valor, minimo), maximo)


def _entero(nombre: str, defecto: int, minimo: int) -> int:
    try:
        valor = int(_entorno(nombre, str(defecto)) or defecto)
    except ValueError:
        return defecto
    return max(valor, minimo)


def _normalizar(texto: object) -> str:
    sin_tildes = unicodedata.normalize("NFKD", str(texto or ""))
    sin_tildes = sin_tildes.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", " ", sin_tildes.lower()).strip()


def clase_valida(valor: object) -> Optional[str]:
    """Mapea la respuesta libre del proveedor a una de las tres clases.

    Devuelve None para "Otro", "Ninguno", valores vacios o clases inventadas.
    """
    normalizado = _normalizar(valor)
    if not normalizado or normalizado in _NO_CLASES:
        return None
    tokens = set(normalizado.split())
    for alias, clase in _ALIAS.items():
        if alias in tokens or normalizado == alias:
            return clase
    # Variantes como "plastico_pet" o "lata-de-aluminio" ya quedaron separadas
    # por espacios; se acepta coincidencia parcial solo para alias largos.
    for alias, clase in _ALIAS.items():
        if len(alias) >= 5 and alias in normalizado:
            return clase
    return None


def _confianza(valor: object) -> Optional[float]:
    if isinstance(valor, str):
        valor = valor.strip().replace("%", "")
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        return None
    if 1 < numero <= 100:
        numero /= 100.0
    if not 0 <= numero <= 1:
        return None
    return round(numero, 4)


def _host_publico(url: str) -> str:
    try:
        partes = urllib.parse.urlparse(url)
        host = partes.hostname or ""
        if partes.port:
            host = f"{host}:{partes.port}"
        return host
    except ValueError:
        return ""


def _url_chat(url_base: str) -> str:
    base = (url_base or "").strip().rstrip("/")
    if base.endswith("/chat/completions"):
        return base
    return base + "/chat/completions"


@dataclass(frozen=True)
class ConfigRespaldo:
    habilitado: bool
    api_url: str
    api_key: str
    modelo: str
    timeout: float
    umbral: float
    max_por_minuto: int
    enfriamiento: int
    max_fallos: int
    motivo: str

    @property
    def proveedor(self) -> str:
        return _host_publico(self.api_url)

    @classmethod
    def desde_entorno(cls) -> "ConfigRespaldo":
        clave = _entorno("FALLBACK_VISION_API_KEY")
        modelo = _entorno("FALLBACK_VISION_MODEL")
        bandera = _entorno("FALLBACK_VISION_ENABLED", "auto").lower()
        url = _url_chat(_entorno("FALLBACK_VISION_API_URL", "https://api.openai.com/v1"))

        motivo = ""
        partes = urllib.parse.urlparse(url)
        if partes.scheme not in ("https", "http") or not partes.netloc:
            motivo = "url_invalida"
        elif bandera in {"0", "false", "no", "off", "nunca"}:
            motivo = "deshabilitado_por_configuracion"
        elif not clave:
            motivo = "sin_api_key"
        elif not modelo:
            motivo = "sin_modelo"
        habilitado = not motivo

        return cls(
            habilitado=habilitado,
            api_url=url,
            api_key=clave,
            modelo=modelo,
            timeout=_flotante("FALLBACK_VISION_TIMEOUT", 6.0, 1.0, _TIMEOUT_MAXIMO),
            umbral=_flotante("FALLBACK_VISION_UMBRAL", _UMBRAL_POR_DEFECTO, 0.0, 1.0),
            max_por_minuto=_entero(
                "FALLBACK_VISION_MAX_POR_MINUTO", _MAX_LLAMADAS_POR_DEFECTO, 0
            ),
            enfriamiento=_entero("FALLBACK_VISION_ENFRIAMIENTO", 60, 5),
            max_fallos=_entero("FALLBACK_VISION_MAX_FALLOS", 3, 1),
            motivo=motivo,
        )


@dataclass
class ResultadoRespaldo:
    usado: bool = False
    aceptado: bool = False
    clase: Optional[str] = None
    confianza: Optional[float] = None
    motivo: str = ""
    error: Optional[str] = None
    latencia_ms: int = 0
    modelo: str = ""
    proveedor: str = ""

    def como_dict(self) -> dict:
        """Vista publica para `/predict`; nunca incluye la clave."""
        return {
            "usado": self.usado,
            "aceptado": self.aceptado,
            "clase": self.clase,
            "confianza": self.confianza,
            "motivo": self.motivo,
            "error": self.error,
            "latencia_ms": self.latencia_ms,
            "modelo": self.modelo,
            "proveedor": self.proveedor,
        }


class _Estado:
    def __init__(self) -> None:
        self.bloqueo = threading.Lock()
        self.llamadas: deque[float] = deque()
        self.fallos_consecutivos = 0
        self.bloqueado_hasta = 0.0
        self.ultimo_error: Optional[str] = None
        self.total_llamadas = 0
        self.total_exitos = 0
        self.total_fallos = 0


_estado = _Estado()


def resetear_estado() -> None:
    """Reinicia cuota y circuit breaker (util para pruebas y reinicios)."""
    global _estado
    _estado = _Estado()


def _permitir_llamada(cfg: ConfigRespaldo, ahora: float) -> tuple[bool, str]:
    with _estado.bloqueo:
        if _estado.bloqueado_hasta:
            if ahora < _estado.bloqueado_hasta:
                return False, "circuito_abierto"
            # Fin del enfriamiento: se permite un intento de prueba.
            _estado.bloqueado_hasta = 0.0
            _estado.fallos_consecutivos = 0
        while _estado.llamadas and ahora - _estado.llamadas[0] >= 60:
            _estado.llamadas.popleft()
        if cfg.max_por_minuto > 0 and len(_estado.llamadas) >= cfg.max_por_minuto:
            return False, "limite_llamadas"
        _estado.llamadas.append(ahora)
        _estado.total_llamadas += 1
        return True, ""


def _marcar_exito() -> None:
    with _estado.bloqueo:
        _estado.fallos_consecutivos = 0
        _estado.bloqueado_hasta = 0.0
        _estado.ultimo_error = None
        _estado.total_exitos += 1


def _marcar_fallo(cfg: ConfigRespaldo, error: str) -> None:
    with _estado.bloqueo:
        _estado.fallos_consecutivos += 1
        _estado.total_fallos += 1
        _estado.ultimo_error = error
        if _estado.fallos_consecutivos >= cfg.max_fallos:
            _estado.bloqueado_hasta = time.monotonic() + cfg.enfriamiento


def esta_habilitado() -> bool:
    return ConfigRespaldo.desde_entorno().habilitado


def mensaje_arranque() -> str:
    cfg = ConfigRespaldo.desde_entorno()
    if cfg.habilitado:
        return f"habilitado ({cfg.modelo} en {cfg.proveedor})"
    return f"deshabilitado ({cfg.motivo})"


def resumen_publico() -> dict:
    """Estado observable para `/version`; sin claves ni contenido de imagenes."""
    cfg = ConfigRespaldo.desde_entorno()
    with _estado.bloqueo:
        circuito = _estado.bloqueado_hasta > time.monotonic()
        resumen = {
            "habilitado": cfg.habilitado,
            "motivo": cfg.motivo or None,
            "proveedor": cfg.proveedor or None,
            "modelo": cfg.modelo or None,
            "umbral": cfg.umbral,
            "timeout_s": cfg.timeout,
            "limite_por_minuto": cfg.max_por_minuto,
            "llamadas": _estado.total_llamadas,
            "exitos": _estado.total_exitos,
            "fallos": _estado.total_fallos,
            "circuito_abierto": circuito,
            "ultimo_error": _estado.ultimo_error,
        }
    return resumen


def _preparar_imagen(imagen_bytes: bytes) -> str:
    """Reescala a 1024 px y reencodea a JPEG para bajar costo y latencia."""
    with Image.open(io.BytesIO(imagen_bytes)) as imagen:
        imagen = imagen.convert("RGB")
        imagen.thumbnail((_MAX_LADO_IMAGEN, _MAX_LADO_IMAGEN), Image.LANCZOS)
        salida = io.BytesIO()
        imagen.save(salida, format="JPEG", quality=85, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(salida.getvalue()).decode("ascii")


def _cuerpo_peticion(cfg: ConfigRespaldo, imagen_data_uri: str) -> dict:
    return {
        "model": cfg.modelo,
        "temperature": 0,
        "max_tokens": 120,
        "messages": [
            {
                "role": "system",
                "content": "Respondes solo con JSON valido, sin markdown.",
            },
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": _PROMPT},
                    {"type": "image_url", "image_url": {"url": imagen_data_uri}},
                ],
            },
        ],
    }


def _texto_de_respuesta(crudo: bytes) -> str:
    datos = json.loads(crudo.decode("utf-8", "replace"))
    elecciones = datos.get("choices") or []
    if not elecciones:
        raise ValueError("respuesta_sin_choices")
    mensaje = (elecciones[0] or {}).get("message") or {}
    contenido = mensaje.get("content")
    if isinstance(contenido, list):
        contenido = "".join(
            parte.get("text", "") for parte in contenido if isinstance(parte, dict)
        )
    if not isinstance(contenido, str) or not contenido.strip():
        raise ValueError("respuesta_sin_texto")
    return contenido


def _parsear_texto(texto: str) -> tuple[Optional[str], Optional[float], str]:
    limpio = texto.strip()
    if limpio.startswith("```"):
        limpio = re.sub(r"^```[a-zA-Z]*\s*", "", limpio)
        limpio = re.sub(r"\s*```$", "", limpio)
    inicio, fin = limpio.find("{"), limpio.rfind("}")
    if inicio < 0 or fin <= inicio:
        raise ValueError("respuesta_no_json")
    datos = json.loads(limpio[inicio:fin + 1])
    clase = clase_valida(
        datos.get("clase") or datos.get("material") or datos.get("label")
    )
    confianza = _confianza(datos.get("confianza", datos.get("confidence")))
    motivo = str(datos.get("motivo") or datos.get("reason") or "").strip()[:160]
    return clase, confianza, motivo


def _leer_error_http(error: urllib.error.HTTPError) -> str:
    """Devuelve solo el codigo; el cuerpo del proveedor no se registra."""
    try:
        error.read(2048)
    except Exception:
        pass
    return f"http_{error.code}"


def identificar(imagen_bytes: bytes, mime: str = "image/jpeg") -> ResultadoRespaldo:
    """Consulta la API externa y devuelve un veredicto acotado a 3 clases.

    No lanza excepciones hacia `/predict`: cualquier fallo se devuelve como
    `ResultadoRespaldo` con `usado=False`/`aceptado=False` y un motivo estable.
    `mime` se acepta por compatibilidad; la imagen se reencodea siempre a JPEG.
    """
    del mime  # la imagen se normaliza a JPEG antes de enviarla
    cfg = ConfigRespaldo.desde_entorno()
    if not cfg.habilitado:
        return ResultadoRespaldo(motivo=cfg.motivo or "deshabilitado")

    permitido, motivo = _permitir_llamada(cfg, time.monotonic())
    if not permitido:
        return ResultadoRespaldo(
            motivo=motivo, modelo=cfg.modelo, proveedor=cfg.proveedor
        )

    inicio = time.perf_counter()
    try:
        imagen_data_uri = _preparar_imagen(imagen_bytes)
        peticion = urllib.request.Request(
            cfg.api_url,
            data=json.dumps(_cuerpo_peticion(cfg, imagen_data_uri)).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Authorization": f"Bearer {cfg.api_key}",
                "User-Agent": "EcoLearn-Chile/1.0",
            },
            method="POST",
        )
        with urllib.request.urlopen(peticion, timeout=cfg.timeout) as respuesta:
            crudo = respuesta.read(_MAX_RESPUESTA + 1)
        if len(crudo) > _MAX_RESPUESTA:
            raise ValueError("respuesta_muy_grande")

        clase, confianza, _motivo_modelo = _parsear_texto(_texto_de_respuesta(crudo))
        latencia_ms = int((time.perf_counter() - inicio) * 1000)

        if clase is None:
            _marcar_exito()
            return ResultadoRespaldo(
                usado=True,
                clase=None,
                confianza=confianza,
                motivo="clase_no_valida",
                latencia_ms=latencia_ms,
                modelo=cfg.modelo,
                proveedor=cfg.proveedor,
            )
        if confianza is None:
            _marcar_exito()
            return ResultadoRespaldo(
                usado=True,
                clase=clase,
                confianza=None,
                motivo="confianza_no_valida",
                latencia_ms=latencia_ms,
                modelo=cfg.modelo,
                proveedor=cfg.proveedor,
            )
        if confianza < cfg.umbral:
            _marcar_exito()
            return ResultadoRespaldo(
                usado=True,
                clase=clase,
                confianza=confianza,
                motivo="confianza_insuficiente",
                latencia_ms=latencia_ms,
                modelo=cfg.modelo,
                proveedor=cfg.proveedor,
            )

        _marcar_exito()
        return ResultadoRespaldo(
            usado=True,
            aceptado=True,
            clase=clase,
            confianza=confianza,
            motivo="ok",
            latencia_ms=latencia_ms,
            modelo=cfg.modelo,
            proveedor=cfg.proveedor,
        )
    except urllib.error.HTTPError as error:
        codigo = _leer_error_http(error)
        _marcar_fallo(cfg, codigo)
        return ResultadoRespaldo(
            usado=True,
            motivo="error_proveedor",
            error=codigo,
            latencia_ms=int((time.perf_counter() - inicio) * 1000),
            modelo=cfg.modelo,
            proveedor=cfg.proveedor,
        )
    except Exception as error:  # red, timeout, JSON invalido, imagen ilegible
        codigo = type(error).__name__
        _marcar_fallo(cfg, codigo)
        return ResultadoRespaldo(
            usado=True,
            motivo="error_proveedor",
            error=codigo,
            latencia_ms=int((time.perf_counter() - inicio) * 1000),
            modelo=cfg.modelo,
            proveedor=cfg.proveedor,
        )
