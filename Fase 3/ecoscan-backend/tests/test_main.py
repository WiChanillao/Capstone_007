"""Pruebas unitarias de la app FastAPI (main.py) para cobertura global del backend.

Las escrituras en MySQL se simulan con monkeypatch: las pruebas no modifican
las 48 filas reales de la base ecoscan.
"""
import io
from collections import defaultdict, deque

import numpy as np
import pytest
from fastapi.testclient import TestClient
from PIL import Image

import main

client = TestClient(main.app)


def _imagen(nitida: bool) -> bytes:
    """Devuelve PNG en bytes: plano (borrosa) o con ruido (nítida)."""
    if nitida:
        rng = np.random.default_rng(7)
        arr = rng.integers(0, 256, size=(224, 224, 3), dtype=np.uint8)
    else:
        arr = np.full((224, 224, 3), 128, dtype=np.uint8)
    buf = io.BytesIO()
    Image.fromarray(arr).save(buf, format="PNG")
    return buf.getvalue()


class _Caja:
    def __init__(self, clase, confianza):
        self.cls = [clase]
        self.conf = [confianza]


class _ModeloFalso:
    """Modelo determinista para probar el flujo sin depender de la inferencia real."""
    names = {0: "Aluminio", 1: "Carton", 2: "Plastico"}

    def __init__(self, cajas):
        self.cajas = cajas

    def __call__(self, imagen):
        return [type("Resultado", (), {"boxes": self.cajas})()]


def _sin_escritura(monkeypatch):
    """Aísla las pruebas de la BD real."""
    monkeypatch.setattr(main, "guardar_resultado_escaneo", lambda *a, **k: None)


def test_raiz_expone_modelo_y_estado():
    r = client.get("/")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["modelo_activo"] == main.MODEL_PATH


def test_version_expone_sha256_y_dataset():
    r = client.get("/version")
    assert r.status_code == 200
    body = r.json()
    assert body["modelo"] == main.MODEL_PATH
    assert len(body["sha256"]) == 64
    assert body["dataset_version"] == "ecoscan-3clases-v1"
    assert body["clases"] == ["Aluminio", "Carton", "Plastico"]


def test_health_informa_conexion_mysql(monkeypatch):
    """Simula MySQL: en CI no hay base de datos y /health debe seguir siendo 'ok'
    cuando la conexión está disponible. Comprobar el estado real de la BD
    corresponde a las pruebas de integración con Docker."""

    class _Consulta:
        def count(self):
            return 48

    class _Sesion:
        def query(self, *_args, **_kwargs):
            return _Consulta()

        def close(self):
            pass

    monkeypatch.setattr(main, "db_activa", True)
    monkeypatch.setattr(main, "SessionLocal", lambda: _Sesion())

    r = client.get("/health")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["mysql_conectado"] is True
    assert body["escaneos_registrados"] >= 48


def test_health_reporta_degraded_sin_mysql(monkeypatch):
    """Sin MySQL el servicio sigue respondiendo 200, pero marca 'degraded'."""
    monkeypatch.setattr(main, "db_activa", False)
    monkeypatch.setattr(main, "SessionLocal", None)

    r = client.get("/health")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "degraded"
    assert body["mysql_conectado"] is False


def test_health_degrada_si_mysql_falla_despues_del_arranque(monkeypatch):
    cierres = []

    class SesionCaida:
        def query(self, *_args):
            raise RuntimeError("detalle interno")

        def close(self):
            cierres.append(True)

    monkeypatch.setattr(main, "db_activa", True)
    monkeypatch.setattr(main, "SessionLocal", SesionCaida)

    respuesta = client.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json()["status"] == "degraded"
    assert respuesta.json()["mysql_conectado"] is False
    assert "error_mysql" not in respuesta.json()
    assert cierres == [True]


def test_cabeceras_de_seguridad_en_todas_las_respuestas():
    r = client.get("/health")
    esperadas = (
        "x-content-type-options",
        "x-frame-options",
        "referrer-policy",
        "strict-transport-security",
        "permissions-policy",
        "content-security-policy",
    )
    for cabecera in esperadas:
        assert cabecera in r.headers


def test_origenes_se_leen_de_variable_incluido_un_tunel(monkeypatch):
    """La URL del túnel se configura por entorno; nunca con comodín."""
    monkeypatch.setenv(
        "CORS_ORIGINS", "https://demo.trycloudflare.com, http://localhost:5173"
    )
    origenes = main.origenes_permitidos()
    assert origenes == ["https://demo.trycloudflare.com", "http://localhost:5173"]
    assert "*" not in origenes


def test_cors_rechaza_comodin(monkeypatch):
    import pytest

    monkeypatch.setenv("CORS_ORIGINS", "http://localhost:5173,*")
    with pytest.raises(ValueError, match="CORS_ORIGINS"):
        main.origenes_permitidos()


def test_cors_acepta_solo_origen_configurado():
    origen = main.ORIGENES_PERMITIDOS[0]
    r = client.get("/health", headers={"Origin": origen})
    assert r.headers.get("access-control-allow-origin") == origen

    r = client.get(
        "/health", headers={"Origin": "https://no-configurado.trycloudflare.com"}
    )
    assert r.status_code == 200
    assert "access-control-allow-origin" not in r.headers


def test_csp_sin_comodin_y_con_origenes_de_entorno():
    r = client.get("/health")
    connect = r.headers["content-security-policy"].split("connect-src ")[1].split(";")[0]
    assert connect.startswith("'self'")
    assert "*" not in connect
    for origen in main.ORIGENES_PERMITIDOS:
        assert origen in connect


def test_ip_real_confia_en_cabecera_solo_desde_la_red_de_nginx():
    """Desde la red de nginx se usa X-Real-IP; desde fuera se ignora."""
    assert main.ip_real("172.18.0.4", {"x-real-ip": "10.0.0.7"}) == "10.0.0.7"
    assert main.ip_real(
        "172.18.0.4", {"x-forwarded-for": "10.0.0.8, 172.18.0.4"}
    ) == "10.0.0.8"
    # Origen externo: la cabecera falsificada no altera la clave.
    assert main.ip_real("203.0.113.9", {"x-real-ip": "10.0.0.7"}) == "203.0.113.9"
    # Cabecera mal formada: se conserva la IP del socket.
    assert main.ip_real("172.18.0.4", {"x-real-ip": "no-es-una-ip"}) == "172.18.0.4"


def test_ip_real_ignora_el_gateway_del_puerto_publicado():
    """El gateway no es nginx: no puede falsificar la IP ni la cuota."""
    assert main.ip_real("172.18.0.1", {"x-real-ip": "10.0.0.7"}) == "172.18.0.1"
    assert main.ip_real(
        "172.18.0.1", {"x-forwarded-for": "10.0.0.8, 172.18.0.4"}
    ) == "172.18.0.1"


def test_rate_limit_gateway_no_altera_cuota_con_xff(monkeypatch):
    """Cabeceras falsas desde el gateway siguen gastando la misma cuota."""
    monkeypatch.setattr(main, "_solicitudes", defaultdict(deque))
    monkeypatch.setattr(main, "_LIMIT_MINUTO", 2)
    imagen = _imagen(nitida=True)
    cliente_gateway = TestClient(main.app, client=("172.18.0.1", 5000))
    for ip_falsa in ("10.0.0.7", "10.0.0.8"):
        r = cliente_gateway.post(
            "/predict", files={"file": ("a.png", imagen, "image/png")},
            headers={"x-real-ip": ip_falsa},
        )
        assert r.status_code == 200
    rechazada = cliente_gateway.post(
        "/predict", files={"file": ("a.png", imagen, "image/png")},
        headers={"x-real-ip": "10.0.0.9"},
    )
    assert rechazada.status_code == 429
    assert rechazada.json()["detail"]["codigo"] == "DEMASIADAS_SOLICITUDES"


def test_rate_limit_no_comparte_cuota_entre_ips_reales(monkeypatch):
    """Dos visitantes distintos detrás del mismo proxy tienen cuota independiente."""
    monkeypatch.setattr(main, "_solicitudes", defaultdict(deque))
    monkeypatch.setattr(main, "_LIMIT_MINUTO", 2)
    monkeypatch.setattr(
        main, "ip_real", lambda cliente, cabeceras: cabeceras.get("x-real-ip", cliente)
    )
    imagen = _imagen(nitida=True)
    cuota_agotada = None
    for _ in range(2):
        cuota_agotada = client.post(
            "/predict", files={"file": ("a.png", imagen, "image/png")},
            headers={"x-real-ip": "10.0.0.7"},
        )
    assert cuota_agotada.status_code == 200
    rechazada = client.post(
        "/predict", files={"file": ("a.png", imagen, "image/png")},
        headers={"x-real-ip": "10.0.0.7"},
    )
    assert rechazada.status_code == 429
    assert rechazada.json()["detail"]["codigo"] == "DEMASIADAS_SOLICITUDES"
    # La otra IP conserva su cuota a pesar de venir por el mismo proxy.
    otra = client.post(
        "/predict", files={"file": ("b.png", imagen, "image/png")},
        headers={"x-real-ip": "10.0.0.8"},
    )
    assert otra.status_code == 200


def test_predict_rechaza_archivo_que_no_es_imagen(monkeypatch):
    _sin_escritura(monkeypatch)
    r = client.post("/predict", files={"file": ("mal.txt", b"no imagen", "text/plain")})
    assert r.status_code == 400
    detalle = r.json()["detail"]
    assert detalle["codigo"] == "FORMATO_NO_VALIDO"
    assert detalle["campo"] == "file"


def test_foto_lisa_con_detecciones_devuelve_200_con_aviso(monkeypatch):
    """La nitidez baja NO rechaza si el modelo identificó el residuo."""
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([_Caja(1, 0.89)]))
    r = client.post(
        "/predict",
        files={"file": ("caja_lisa.png", _imagen(nitida=False), "image/png")},
    )
    assert r.status_code == 200
    cuerpo = r.json()
    assert cuerpo["detecciones"][0]["clase"] == "Carton"
    assert cuerpo["calidad_imagen"]["aviso"] == "baja_nitidez"
    assert cuerpo["calidad_imagen"]["nitidez"] < main.UMBRAL_NITIDEZ


def test_foto_normal_incluye_calidad_sin_aviso(monkeypatch):
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([_Caja(1, 0.83)]))
    r = client.post(
        "/predict",
        files={"file": ("nitida.png", _imagen(nitida=True), "image/png")},
    )
    assert r.status_code == 200
    calidad = r.json()["calidad_imagen"]
    assert calidad["aviso"] is None
    assert calidad["nitidez"] >= main.UMBRAL_NITIDEZ


def test_todos_los_codigos_del_contrato_incluyen_codigo_mensaje_campo(monkeypatch):
    """Los 4xx del propio endpoint cumplen el contrato (429 se prueba aparte)."""
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "_LIMIT_MINUTO", 10000)
    respuestas = [
        client.post("/predict", files={"file": ("x.txt", b"x", "text/plain")}),          # FORMATO_NO_VALIDO
        client.post("/predict", files={"file": ("x.png", b"roto", "image/png")}),        # ARCHIVO_CORRUPTO
        client.post("/predict", files={"file": ("x.png", b"x" * (main.MAX_TAMANO_ARCHIVO + 1), "image/png")}),  # 413
        client.post("/predict", files={"file": ("x.png", _imagen(False), "image/png")}),  # IMAGEN_BORROSA
        client.post("/predict", data={"id_sesion": "mala!"},
                    files={"file": ("x.png", _imagen(True), "image/png")}),               # ID_SESION_INVALIDO
    ]
    codigos = []
    for respuesta in respuestas:
        assert respuesta.status_code in (400, 413, 422)
        detalle = respuesta.json()["detail"]
        assert set(detalle) == {"codigo", "mensaje", "campo"}
        assert detalle["mensaje"] and detalle["campo"]
        codigos.append(detalle["codigo"])
    assert codigos == ["FORMATO_NO_VALIDO", "ARCHIVO_CORRUPTO", "ARCHIVO_MUY_PESADO",
                       "IMAGEN_BORROSA", "ID_SESION_INVALIDO"]


def test_rechazo_registra_codigo_mime_bytes_y_dimensiones(caplog, monkeypatch):
    """El log de rechazo no guarda la imagen, solo metadata."""
    monkeypatch.setattr(main, "_LIMIT_MINUTO", 10000)
    with caplog.at_level("INFO", logger="ecoscan"):
        client.post("/predict", files={"file": ("x.png", b"roto", "image/png")})
    lineas = [r.message for r in caplog.records if '"evento": "rechazo"' in r.message]
    assert lineas
    assert "ARCHIVO_CORRUPTO" in lineas[0]
    assert "mime" in lineas[0] and "bytes" in lineas[0]


def test_deteccion_rechazada_guarda_material_compatible_con_constraint(monkeypatch):
    """CONFIANZA_BAJA conserva id_material: ck_inf_ok_material ya lo permite."""
    guardados = []
    monkeypatch.setattr(main, "db_activa", True)
    monkeypatch.setattr(main, "guardar_resultado_escaneo",
                        lambda sesion, datos, escaneo: guardados.extend(datos))
    monkeypatch.setattr(main, "model", _ModeloFalso([_Caja(1, 0.27)]))
    r = client.post(
        "/predict",
        data={"id_sesion": "sesion-rechazada"},
        files={"file": ("foto.png", _imagen(nitida=True), "image/png")},
    )
    assert r.status_code == 200
    assert any(g.resultado == "CONFIANZA_BAJA" and g.id_material == 1 for g in guardados)


def test_predict_rechaza_foto_borrosa(monkeypatch):
    _sin_escritura(monkeypatch)
    r = client.post(
        "/predict",
        files={"file": ("borrosa.png", _imagen(nitida=False), "image/png")},
    )
    assert r.status_code == 400
    detalle = r.json()["detail"]
    assert detalle["codigo"] == "IMAGEN_BORROSA"
    assert detalle["campo"] == "file"


def test_predict_devuelve_estructura_con_imagen_nitida(monkeypatch):
    _sin_escritura(monkeypatch)
    r = client.post(
        "/predict",
        data={"id_sesion": "sesion-de-prueba-unitaria"},
        files={"file": ("nitida.png", _imagen(nitida=True), "image/png")},
    )
    assert r.status_code == 200
    body = r.json()
    for clave in ("detecciones", "detecciones_rechazadas", "conteo_materiales",
                  "modelo_usado", "id_sesion", "umbral_confianza", "latencia_ms"):
        assert clave in body
    assert body["id_sesion"] == "sesion-de-prueba-unitaria"
    assert body["umbral_confianza"] == main.UMBRAL_CONFIANZA


def test_predict_rechaza_archivo_corrupto(monkeypatch):
    """MIME válido pero contenido corrupto: verify() debe dar 400, no 500."""
    _sin_escritura(monkeypatch)
    r = client.post(
        "/predict",
        files={"file": ("corrupto.png", b"contenido que no es una imagen", "image/png")},
    )
    assert r.status_code == 400
    detalle = r.json()["detail"]
    assert detalle["codigo"] == "ARCHIVO_CORRUPTO"
    assert detalle["campo"] == "file"


def test_predict_rechaza_archivo_mayor_a_10mb(monkeypatch):
    """La cabecera Content-Length y la lectura limitada deben dar 413."""
    _sin_escritura(monkeypatch)
    datos = b"x" * (main.MAX_TAMANO_ARCHIVO + 1)
    r = client.post(
        "/predict",
        files={"file": ("grande.png", datos, "image/png")},
    )
    assert r.status_code == 413
    detalle = r.json()["detail"]
    assert detalle["codigo"] == "ARCHIVO_MUY_PESADO"
    assert detalle["campo"] == "file"


@pytest.mark.parametrize("sesion_invalida", ["sesion con espacio", "mala!", "x" * 37])
def test_predict_rechaza_id_sesion_invalido(monkeypatch, sesion_invalida):
    """Caracteres no permitidos y longitud > 36 (límite del esquema MySQL) se rechazan con 422."""
    _sin_escritura(monkeypatch)
    r = client.post(
        "/predict",
        data={"id_sesion": sesion_invalida},
        files={"file": ("nitida.png", _imagen(nitida=True), "image/png")},
    )
    assert r.status_code == 422
    assert r.json()["detail"]["codigo"] == "ID_SESION_INVALIDO"


def test_predict_rechaza_mime_no_permitido(monkeypatch):
    """Un PDF con MIME application/pdf se rechaza con 400 antes de abrirlo."""
    _sin_escritura(monkeypatch)
    r = client.post(
        "/predict",
        files={"file": ("documento.pdf", b"%PDF-1.7 contenido de prueba", "application/pdf")},
    )
    assert r.status_code == 400
    detalle = r.json()["detail"]
    assert detalle["codigo"] == "FORMATO_NO_VALIDO"
    assert detalle["campo"] == "file"


def test_predict_acepta_octet_stream_si_el_contenido_es_imagen(monkeypatch):
    """Fotos reales de celular pueden llegar como application/octet-stream."""
    _sin_escritura(monkeypatch)
    r = client.post(
        "/predict",
        data={"id_sesion": "sesion-octet-stream"},
        files={"file": ("foto_celular.jpg", _imagen(nitida=True), "application/octet-stream")},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["id_sesion"] == "sesion-octet-stream"
    for clave in ("detecciones", "detecciones_rechazadas", "conteo_materiales"):
        assert clave in body


def test_predict_rechaza_octet_stream_si_el_contenido_no_es_imagen(monkeypatch):
    """La etiqueta octet-stream no abre la puerta a archivos que no son imágenes."""
    _sin_escritura(monkeypatch)
    r = client.post(
        "/predict",
        files={"file": ("falso.jpg", b"esto no es una imagen", "application/octet-stream")},
    )
    assert r.status_code == 400
    detalle = r.json()["detail"]
    assert detalle["codigo"] == "ARCHIVO_CORRUPTO"
    assert detalle["campo"] == "file"


def test_predict_rechaza_dimensiones_excedidas(monkeypatch):
    """Una imagen por encima del limite de 8000x8000 se rechaza con 400."""
    _sin_escritura(monkeypatch)
    assert main.MAX_DIMENSION_IMAGEN == 8000
    # Se baja el limite durante la prueba para no asignar ~192 MB: la imagen
    # de 224x224 excede el limite reducido y recorre el mismo codigo de error.
    monkeypatch.setattr(main, "MAX_DIMENSION_IMAGEN", 100)
    r = client.post(
        "/predict",
        files={"file": ("gran_de.png", _imagen(nitida=True), "image/png")},
    )
    assert r.status_code == 400
    assert r.json()["detail"]["codigo"] == "DIMENSIONES_EXCEDIDAS"


@pytest.mark.parametrize("falla", [False, True])
def test_predict_informa_si_el_escaneo_fue_guardado(monkeypatch, falla):
    from unittest.mock import Mock

    persistir = Mock(side_effect=RuntimeError if falla else None)
    monkeypatch.setattr(main, "db_activa", True)
    monkeypatch.setattr(main, "guardar_resultado_escaneo", persistir)
    monkeypatch.setattr(main, "model", _ModeloFalso([_Caja(1, 0.90)]))

    respuesta = client.post("/predict", files={"file": ("foto.png", _imagen(True), "image/png")})

    assert respuesta.status_code == 200
    assert respuesta.json()["escaneo_guardado"] is (not falla)
    assert respuesta.json()["detecciones"][0]["clase"] == "Carton"
    assert persistir.call_args.args[2][2] == 1

# ---------------------------------------------------------------------------
# Respaldo multimodal: el modelo local manda; la API externa solo entra cuando
# no hay deteccion aceptada o la mejor confianza queda bajo UMBRAL_RESPALDO.
# ---------------------------------------------------------------------------

def _preparar_respaldo(monkeypatch, resultado, habilitado=True):
    """Aisla /predict de la red y de la cuota real; devuelve el espia de llamadas."""
    monkeypatch.setattr(main, "_solicitudes", defaultdict(deque))
    monkeypatch.setattr(main, "_LIMIT_MINUTO", 10000)
    monkeypatch.setattr(main.respaldo_vision, "esta_habilitado", lambda: habilitado)
    llamadas = []

    def falso_identificar(imagen, mime="image/jpeg"):
        llamadas.append((len(imagen), mime))
        return resultado

    monkeypatch.setattr(main.respaldo_vision, "identificar", falso_identificar)
    return llamadas


def _resultado_respaldo(clase="Plastico", confianza=0.91, aceptado=True, **extra):
    datos = dict(
        usado=True,
        aceptado=aceptado,
        clase=clase if aceptado else None,
        confianza=confianza,
        motivo="ok" if aceptado else "confianza_insuficiente",
        modelo="modelo-externo-de-prueba",
        proveedor="api.example",
        latencia_ms=320,
    )
    datos.update(extra)
    return main.respaldo_vision.ResultadoRespaldo(**datos)


def test_predict_usa_respaldo_si_el_modelo_no_detecta(monkeypatch):
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([]))
    llamadas = _preparar_respaldo(monkeypatch, _resultado_respaldo())

    respuesta = client.post(
        "/predict", files={"file": ("foto.png", _imagen(True), "image/png")}
    )

    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert len(llamadas) == 1
    assert cuerpo["origen_prediccion"] == "respaldo"
    assert cuerpo["detecciones"] == [
        {"clase": "Plastico", "confianza": 0.91, "origen": "respaldo"}
    ]
    assert cuerpo["conteo_materiales"]["Plastico"] == 1
    assert cuerpo["respaldo"]["aceptado"] is True
    assert cuerpo["umbral_respaldo"] == main.UMBRAL_RESPALDO
    assert cuerpo["latencia_local_ms"] <= cuerpo["latencia_ms"]


def test_predict_no_consulta_respaldo_si_la_deteccion_es_segura(monkeypatch):
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([_Caja(1, 0.90)]))
    llamadas = _preparar_respaldo(monkeypatch, _resultado_respaldo())

    respuesta = client.post(
        "/predict", files={"file": ("foto.png", _imagen(True), "image/png")}
    )

    assert respuesta.status_code == 200
    assert llamadas == []
    assert respuesta.json()["origen_prediccion"] == "local"


def test_predict_usa_respaldo_si_la_confianza_local_es_baja(monkeypatch):
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([_Caja(1, 0.55)]))
    _preparar_respaldo(monkeypatch, _resultado_respaldo("Plastico", 0.92))

    respuesta = client.post(
        "/predict", files={"file": ("foto.png", _imagen(True), "image/png")}
    )

    cuerpo = respuesta.json()
    assert respuesta.status_code == 200
    assert cuerpo["origen_prediccion"] == "respaldo"
    assert cuerpo["detecciones"][0]["clase"] == "Plastico"
    assert cuerpo["conteo_materiales"] == {"Aluminio": 0, "Carton": 0, "Plastico": 1}
    reemplazadas = [d for d in cuerpo["detecciones_rechazadas"]
                    if d.get("motivo") == "reemplazada_por_respaldo"]
    assert reemplazadas and reemplazadas[0]["clase"] == "Carton"


def test_respaldo_rescata_una_foto_borrosa(monkeypatch):
    """Con respaldo aceptado, la nitidez baja no debe producir un 400."""
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([]))
    _preparar_respaldo(monkeypatch, _resultado_respaldo("Aluminio", 0.88))

    respuesta = client.post(
        "/predict", files={"file": ("borrosa.png", _imagen(False), "image/png")}
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["detecciones"][0]["clase"] == "Aluminio"


def test_respaldo_sin_veredicto_mantiene_el_400_por_nitidez(monkeypatch):
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([]))
    _preparar_respaldo(
        monkeypatch,
        _resultado_respaldo(aceptado=False, motivo="confianza_insuficiente"),
    )

    respuesta = client.post(
        "/predict", files={"file": ("borrosa.png", _imagen(False), "image/png")}
    )

    assert respuesta.status_code == 400
    assert respuesta.json()["detail"]["codigo"] == "IMAGEN_BORROSA"


def test_respaldo_caido_no_rompe_la_respuesta_local(monkeypatch):
    _sin_escritura(monkeypatch)
    monkeypatch.setattr(main, "model", _ModeloFalso([]))
    _preparar_respaldo(
        monkeypatch,
        _resultado_respaldo(
            aceptado=False, motivo="error_proveedor", error="TimeoutError"
        ),
    )

    respuesta = client.post(
        "/predict", files={"file": ("foto.png", _imagen(True), "image/png")}
    )

    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["detecciones"] == []
    assert cuerpo["origen_prediccion"] == "local"
    assert cuerpo["respaldo"]["error"] == "TimeoutError"


def test_respaldo_atribuye_el_escaneo_en_base_de_datos(monkeypatch):
    guardados, escaneos = [], []

    def capturar(_sesion, inferencias, escaneo):
        guardados.extend(inferencias)
        escaneos.append(escaneo)

    monkeypatch.setattr(main, "db_activa", True)
    monkeypatch.setattr(main, "guardar_resultado_escaneo", capturar)
    monkeypatch.setattr(main, "model", _ModeloFalso([]))
    _preparar_respaldo(monkeypatch, _resultado_respaldo("Plastico", 0.93))

    respuesta = client.post(
        "/predict",
        data={"id_sesion": "sesion-respaldo"},
        files={"file": ("foto.png", _imagen(True), "image/png")},
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["escaneo_guardado"] is True
    assert escaneos and escaneos[0][1] == "respaldo:modelo-externo-de-prueba"
    assert guardados and guardados[0].resultado == "OK"
    assert guardados[0].id_material == 2


def test_version_expone_estado_del_respaldo_sin_la_clave(monkeypatch):
    monkeypatch.setenv("FALLBACK_VISION_API_KEY", "secreto-que-no-debe-salir")
    monkeypatch.setenv("FALLBACK_VISION_MODEL", "modelo-de-prueba")

    respuesta = client.get("/version")

    assert respuesta.status_code == 200
    assert respuesta.json()["respaldo_vision"]["habilitado"] is True
    assert "secreto-que-no-debe-salir" not in respuesta.text
