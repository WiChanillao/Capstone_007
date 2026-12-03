"""Pruebas del respaldo multimodal sin red ni credenciales reales.

Se monkeypatchea `urllib.request.urlopen` para verificar el contrato con el
proveedor, el parseo de la respuesta, el circuit breaker y la cuota. Ninguna
prueba sale a Internet.
"""
import io
import json
import urllib.error

import pytest
from PIL import Image

import respaldo_vision as rv

_VARIABLES = (
    "FALLBACK_VISION_ENABLED",
    "FALLBACK_VISION_API_URL",
    "FALLBACK_VISION_API_KEY",
    "FALLBACK_VISION_MODEL",
    "FALLBACK_VISION_TIMEOUT",
    "FALLBACK_VISION_UMBRAL",
    "FALLBACK_VISION_MAX_POR_MINUTO",
    "FALLBACK_VISION_ENFRIAMIENTO",
    "FALLBACK_VISION_MAX_FALLOS",
)


def _imagen(lado=64):
    buf = io.BytesIO()
    Image.new("RGB", (lado, lado), (20, 180, 90)).save(buf, format="PNG")
    return buf.getvalue()


def _configurar(monkeypatch, **extra):
    monkeypatch.setenv("FALLBACK_VISION_API_KEY", "clave-solo-de-prueba")
    monkeypatch.setenv("FALLBACK_VISION_MODEL", "modelo-solo-de-prueba")
    monkeypatch.setenv("FALLBACK_VISION_MAX_POR_MINUTO", "100")
    for clave, valor in extra.items():
        monkeypatch.setenv(clave, str(valor))


class _Respuesta:
    def __init__(self, contenido: dict):
        self._cuerpo = json.dumps(contenido).encode("utf-8")

    def read(self, cantidad=-1):
        return self._cuerpo

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False


def _respuesta_clase(clase: str, confianza: float = 0.9):
    return {
        "choices": [
            {
                "message": {
                    "content": json.dumps(
                        {"clase": clase, "confianza": confianza, "motivo": "prueba"}
                    )
                }
            }
        ]
    }


@pytest.fixture(autouse=True)
def _entorno_limpio(monkeypatch):
    for nombre in _VARIABLES:
        monkeypatch.delenv(nombre, raising=False)
    rv.resetear_estado()
    yield
    rv.resetear_estado()


def test_sin_credenciales_queda_deshabilitado_y_no_llama(monkeypatch):
    llamado = []
    monkeypatch.setattr(rv.urllib.request, "urlopen", lambda *a, **k: llamado.append(1))

    resultado = rv.identificar(_imagen())

    assert llamado == []
    assert resultado.usado is False
    assert resultado.aceptado is False
    assert resultado.motivo == "sin_api_key"


def test_bandera_false_deshabilita_aunque_haya_clave(monkeypatch):
    _configurar(monkeypatch, FALLBACK_VISION_ENABLED="false")

    assert rv.esta_habilitado() is False
    assert rv.identificar(_imagen()).motivo == "deshabilitado_por_configuracion"


def test_respuesta_valida_se_acepta_y_arma_la_peticion(monkeypatch):
    _configurar(monkeypatch)
    capturado = {}

    def falso_urlopen(peticion, timeout=None):
        capturado["url"] = peticion.full_url
        capturado["timeout"] = timeout
        capturado["cabeceras"] = dict(peticion.header_items())
        capturado["cuerpo"] = json.loads(peticion.data.decode("utf-8"))
        return _Respuesta(_respuesta_clase("Plastico", 0.91))

    monkeypatch.setattr(rv.urllib.request, "urlopen", falso_urlopen)

    resultado = rv.identificar(_imagen())

    assert resultado.usado is True
    assert resultado.aceptado is True
    assert resultado.clase == "Plastico"
    assert resultado.confianza == 0.91
    assert capturado["url"].endswith("/chat/completions")
    assert capturado["timeout"] == 6.0
    assert capturado["cabeceras"]["Authorization"] == "Bearer clave-solo-de-prueba"
    assert capturado["cuerpo"]["model"] == "modelo-solo-de-prueba"
    imagen = capturado["cuerpo"]["messages"][1]["content"][1]["image_url"]["url"]
    assert imagen.startswith("data:image/jpeg;base64,")


def test_imagen_grande_se_reescala_antes_de_enviar(monkeypatch):
    _configurar(monkeypatch)
    capturado = {}

    def falso_urlopen(peticion, timeout=None):
        capturado["cuerpo"] = json.loads(peticion.data.decode("utf-8"))
        return _Respuesta(_respuesta_clase("Carton", 0.8))

    monkeypatch.setattr(rv.urllib.request, "urlopen", falso_urlopen)
    rv.identificar(_imagen(2400))

    data_uri = capturado["cuerpo"]["messages"][1]["content"][1]["image_url"]["url"]
    import base64

    crudo = base64.b64decode(data_uri.split(",", 1)[1])
    with Image.open(io.BytesIO(crudo)) as enviada:
        assert max(enviada.size) <= 1024


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("Aluminio", "Aluminio"),
        ("lata de aluminio", "Aluminio"),
        ("Cartón", "Carton"),
        ("caja de carton", "Carton"),
        ("Plástico PET", "Plastico"),
        ("botella", "Plastico"),
        ("Otro", None),
        ("Ninguno", None),
        ("vidrio", None),
        ("", None),
    ],
)
def test_normalizacion_de_clases(texto, esperado):
    assert rv.clase_valida(texto) == esperado


def test_clase_fuera_del_catalogo_no_se_acepta(monkeypatch):
    _configurar(monkeypatch)
    monkeypatch.setattr(
        rv.urllib.request,
        "urlopen",
        lambda *a, **k: _Respuesta(_respuesta_clase("Vidrio", 0.99)),
    )

    resultado = rv.identificar(_imagen())

    assert resultado.usado is True
    assert resultado.aceptado is False
    assert resultado.motivo == "clase_no_valida"


def test_confianza_baja_no_se_acepta(monkeypatch):
    _configurar(monkeypatch)
    monkeypatch.setattr(
        rv.urllib.request,
        "urlopen",
        lambda *a, **k: _Respuesta(_respuesta_clase("Aluminio", 0.4)),
    )

    resultado = rv.identificar(_imagen())

    assert resultado.usado is True
    assert resultado.aceptado is False
    assert resultado.clase == "Aluminio"
    assert resultado.motivo == "confianza_insuficiente"


def test_json_con_markdown_se_extrae(monkeypatch):
    _configurar(monkeypatch)
    contenido = "```json\n{\"clase\":\"Carton\",\"confianza\":0.77}\n```"
    monkeypatch.setattr(
        rv.urllib.request,
        "urlopen",
        lambda *a, **k: _Respuesta({"choices": [{"message": {"content": contenido}}]}),
    )

    resultado = rv.identificar(_imagen())

    assert resultado.aceptado is True
    assert resultado.clase == "Carton"


def test_error_http_se_reporta_sin_filtrar_el_cuerpo(monkeypatch):
    _configurar(monkeypatch)

    def error_429(*_args, **_kwargs):
        raise urllib.error.HTTPError(
            "https://proveedor.example/v1/chat/completions",
            429,
            "Too Many Requests",
            {},
            io.BytesIO(b"detalle interno del proveedor"),
        )

    monkeypatch.setattr(rv.urllib.request, "urlopen", error_429)

    resultado = rv.identificar(_imagen())

    assert resultado.usado is True
    assert resultado.aceptado is False
    assert resultado.motivo == "error_proveedor"
    assert resultado.error == "http_429"
    assert "detalle interno" not in json.dumps(resultado.como_dict())


def test_timeout_se_reporta_como_error_de_proveedor(monkeypatch):
    _configurar(monkeypatch)

    def timeout(*_args, **_kwargs):
        raise TimeoutError("sin respuesta")

    monkeypatch.setattr(rv.urllib.request, "urlopen", timeout)

    resultado = rv.identificar(_imagen())

    assert resultado.aceptado is False
    assert resultado.error == "TimeoutError"
    assert resultado.motivo == "error_proveedor"


def test_circuito_se_abre_tras_fallos_consecutivos(monkeypatch):
    _configurar(monkeypatch, FALLBACK_VISION_MAX_FALLOS="2")
    llamadas = []

    def falla(*_args, **_kwargs):
        llamadas.append(1)
        raise TimeoutError("sin respuesta")

    monkeypatch.setattr(rv.urllib.request, "urlopen", falla)

    assert rv.identificar(_imagen()).motivo == "error_proveedor"
    assert rv.identificar(_imagen()).motivo == "error_proveedor"
    tercera = rv.identificar(_imagen())

    assert tercera.motivo == "circuito_abierto"
    assert tercera.usado is False
    assert len(llamadas) == 2


def test_cuota_por_minuto_evita_llamadas_de_mas(monkeypatch):
    _configurar(monkeypatch, FALLBACK_VISION_MAX_POR_MINUTO="1")
    llamadas = []

    def ok(*_args, **_kwargs):
        llamadas.append(1)
        return _Respuesta(_respuesta_clase("Carton", 0.9))

    monkeypatch.setattr(rv.urllib.request, "urlopen", ok)

    assert rv.identificar(_imagen()).aceptado is True
    segunda = rv.identificar(_imagen())

    assert segunda.usado is False
    assert segunda.motivo == "limite_llamadas"
    assert len(llamadas) == 1


def test_resumen_publico_no_expone_la_clave(monkeypatch):
    _configurar(monkeypatch, FALLBACK_VISION_API_KEY="secreto-que-no-debe-salir")

    resumen = rv.resumen_publico()
    serializado = json.dumps(resumen)

    assert resumen["habilitado"] is True
    assert resumen["modelo"] == "modelo-solo-de-prueba"
    assert "secreto-que-no-debe-salir" not in serializado
    assert "Authorization" not in serializado
