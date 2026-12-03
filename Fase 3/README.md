# EcoLearn Chile — Clasificador Inteligente de Residuos (EcoScan)

Proyecto Capstone. El usuario sube una foto de un residuo, un modelo **YOLO11n**
detecta el material (**Aluminio, Cartón, Plástico**), el backend responde con
instrucciones de reciclaje y guarda el análisis en **MySQL 8**. La app además
ofrece puntos limpios de la Región Metropolitana, un simulador educativo y un
desafío verde.

- **Backend:** FastAPI + Ultralytics (YOLO11n, `best.pt`) + MySQL.
- **Frontend:** React 19 + Vite + Tailwind (PWA, Menú Principal + 4 módulos; impacto integrado en el simulador).
- **Despliegue:** Docker Compose (MySQL + backend + frontend Nginx).
- **Calidad:** pytest, Vitest, Cypress, oxlint, GitHub Actions.

> Antes de leer: el alcance actualizado, los nombres de los módulos y la deuda
> pendiente están en
> [`docs/DOCUMENTACION_GENERAL.md`](docs/DOCUMENTACION_GENERAL.md). El contraste
> de los 161 issues de Jira contra este código está en
> [`docs/AUDITORIA_JIRA.md`](docs/AUDITORIA_JIRA.md). La ruta completa de los
> datos (dataset → modelo → API → MySQL → frontend → BPMN → Jira) está en
> [`docs/TRAZABILIDAD_DATOS.md`](docs/TRAZABILIDAD_DATOS.md).

## Arquitectura

> Diagrama y detalle por archivo: [`docs/ARQUITECTURA.md`](docs/ARQUITECTURA.md).
> El diagrama relacional vigente es
> [`docs/modelo-datos/diagrama_relacional.png`](docs/modelo-datos/diagrama_relacional.png);
> la copia de Fase 2 se retiró por ser idéntica.

```mermaid
flowchart TB
    subgraph CLIENTE["Cliente - navegador / PWA"]
        USUARIO["Ciudadano<br/>cámara o galería"]
        SPA["React 19 + Vite 8 + Tailwind<br/>App.jsx · MapaPuntos.jsx · trivia.js"]
        SESION[("localStorage<br/>ecolearn_id_sesion")]
        USUARIO --> SPA
        SPA <--> SESION
    end

    subgraph FRONTEND["Contenedor frontend - nginx:alpine · 8080"]
        NGINX["/api/ → http://backend:8000/<br/>client_max_body_size 12m"]
        ESTATICO["SPA estática (dist/)"]
        ESTATICO --- NGINX
    end

    subgraph BACKEND["Contenedor backend - python:3.13-slim · 8000"]
        API["FastAPI main.py<br/>/ · /health · /version · /v1/models · /predict<br/>CORS · CSP · rate limit 30 req/IP/min"]
        RUTAS["APIRouter /db · rutas_db.py<br/>14 endpoints"]
        IMAGEN["Validación de imagen<br/>MIME · 10 MB · 8000 px · EXIF · nitidez"]
        MODELO["Ultralytics YOLO · best.pt<br/>3 clases: Aluminio, Cartón, Plástico"]
        ORM["SQLAlchemy<br/>esquema / health"]
        PYMYSQL["PyMySQL<br/>consultas y transaccion de escaneo"]
        API --> IMAGEN --> MODELO
        API --> ORM
        API --> PYMYSQL
        API --> RUTAS --> PYMYSQL
    end

    MYSQL[("MySQL 8 · base ecoscan<br/>15 tablas · volumen mysql_data")]
    MAPAS["Leaflet: OSM / Esri<br/>enlaces a Google Maps"]
    VIDEOS["iframe youtube-nocookie.com"]

    SPA -->|"fetch /api · JSON / FormData"| NGINX
    NGINX -->|"proxy_pass"| API
    SPA -.-> MAPAS
    SPA -.-> VIDEOS
    ORM --> MYSQL
    PYMYSQL --> MYSQL
    MODELO -.->|"detecciones"| API
    API -.->|"JSON"| SPA
```

El frontend consume la API en `VITE_API_URL` (por defecto `/api`, mismo origen;
`nginx.conf:9-16` redirige a `backend:8000`). Así la app funciona también cuando
se comparte por un túnel, sin depender del `127.0.0.1` del visitante. No hay
cuentas ni login: la sesión es un UUID anónimo en `localStorage`.

## Estructura de la carpeta `Fase 3`

Todo está dentro de esta carpeta y los comandos se ejecutan desde `Fase 3/`. En VS Code
conviene abrir esta carpeta para que `.vscode/` aplique.

| Ruta | Contenido |
|---|---|
| `ecoscan-backend/` | API FastAPI (`main.py`), rutas de datos (`rutas_db.py`), `best.pt`, `Dockerfile`, pruebas (`tests/`) |
| `ecoscan-frontend/` | App React + Vite + Tailwind (PWA, Menú Principal + 4 módulos: Escáner IA, Puntos Limpios RM con 35 registros —10 propios y 25 externos sin validar—, Eco-Simulador RM y Desafío Verde RM), `Dockerfile`, Cypress y Vitest |
| `docker/mysql/init/` | `01_schema.sql` (esquema `ecoscan`) y `02_seed.sql` (datos iniciales) |
| `docker-compose.yml` | Stack completo: MySQL 8.0 (host 3307), backend (8000), frontend Nginx (5173) con *healthchecks* |
| `scripts/` | `run.ps1` / `run.sh` / `run.bat` (arranque reproducible), `verificar_docker.ps1`, `instalar_docker.ps1`, `init_local_db.py` |
| `docs/` | CRISP-DM, requisitos (100 RF/RNF), BPMN, modelo de datos, informe de pruebas |
| `../Fase 1/`, `../Fase 2/` | Entregables originales en la raíz del repo; se elevaron sin borrar el historial |
| `.github/workflows/ci.yml` (en la raíz del repo) | CI: pytest + cobertura + pip-audit; frontend: `build` → `test:unit` → `npm audit` (PR 1) |
| `.env.example` | Variables de entorno (copiar a `.env`) |

## Puesta en marcha

### Opción A — Docker

Requisitos: Docker Desktop con WSL2 (en Windows, `scripts/instalar_docker.ps1`
lo instala si falta).

```bash
cp .env.example .env             # Windows: copy .env.example .env
# Editar .env y definir MYSQL_ROOT_PASSWORD (y MYSQL_PASSWORD) con una clave propia
docker compose up --build -d     # MySQL 3307, backend 8000, frontend 5173
docker compose ps                # los 3 servicios deben verse "healthy"
```

> Si `MYSQL_ROOT_PASSWORD` no está en `.env`, `docker compose up` falla con el mensaje
> `Definir MYSQL_ROOT_PASSWORD en .env`.

- App: http://localhost:5173/
- API: http://127.0.0.1:8000/ · Docs: http://127.0.0.1:8000/docs

Atajos de arranque: `scripts\run.ps1 -Docker` (Windows) o `bash scripts/run.sh --docker`.
En VS Code: tarea **"EcoScan: DOCKER (compose up)"**. Para detener: `docker compose down`.

> El backend y el frontend locales (puertos 8000 y 5173) deben estar detenidos
> para que Docker use esos puertos.

### Opción B — Local

```bash
# 1) Variables de entorno
cp .env.example .env            # completar credenciales de MySQL

# 2) Base de datos (MySQL 8 local en 3306)
#    Crear la base `ecoscan` y ejecutar docker/mysql/init/01_schema.sql y 02_seed.sql

# 3) Backend
cd ecoscan-backend
python -m venv venv
venv\Scripts\activate           # Windows  (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
python main.py                  # http://localhost:8000

# 4) Frontend
cd ../ecoscan-frontend
npm install
npm run dev                     # http://localhost:5173
```

## API principal

| Método | Ruta | Descripción |
|---|---|---|
| `POST` | `/predict` | Sube una imagen (`file`) y opcionalmente `id_sesion`; devuelve detecciones, conteo por material y si intervino el respaldo opcional |
| `GET` | `/health` | Estado del servicio, conexión MySQL y modelo activo |
| `GET` | `/v1/models` | Modelo activo en formato tipo OpenAI |
| `GET` | `/db/puntos?comuna=...` | Puntos limpios filtrados por comuna |
| `GET` | `/db/*`, `/impacto`, `/sesiones` | Datos de materiales, hábitos, impacto y sesiones |

## Presentación final

[`docs/presentacion/EcoLearn_Defensa_Final.pptx`](docs/presentacion/EcoLearn_Defensa_Final.pptx)
(41 diapositivas: 26 de presentación y 15 de anexos técnicos): problema, solución,
alcance, BPMN, Scrum + CRISP-DM, Jira, requisitos, modelo de datos, arquitectura,
pruebas, resultados del modelo, video del prototipo, retrospectiva, cierre documental
y anexos técnicos. El PPTX y el PDF enlazado corresponden a la versión revisada
entregada para la defensa. Incluye la versión
[`PDF`](docs/presentacion/EcoLearn_Defensa_Final.pdf).
La versión breve de 11 diapositivas se conserva en
[`EcoLearn_Presentacion_Final_Fase3.pptx`](docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx).

## CRISP-DM

Notebook completo: [`docs/crisp-dm/`](docs/crisp-dm/) (fases 1 a 6 y cierre).

| Fase | Estado |
|---|---|
| 1. Entendimiento del negocio | Hecho |
| 2. Entendimiento de los datos (EDA) | Hecho |
| 3. Preparación (485 etiquetas corregidas, +252 imágenes de aluminio por *oversampling*) | Hecho |
| 4. Modelado (YOLO11n, 50 épocas, transfer learning) | Hecho |
| 5. Evaluación | Hecho; meta `mAP@50 ≥ 0,65` no alcanzada |
| 6. Despliegue | Backend + MySQL + frontend en Docker funcionando |

### Resultados (validación: 61 imágenes, 109 instancias)

| Iteración | Precisión | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|
| 1 — dataset sin limpiar | 0.798 | 0.561 | 0.638 | 0.357 |
| 2 — limpio + balanceo | 0.681 | 0.521 | 0.562 | 0.323 |

Por clase (iteración 2): Aluminio 0.493 · Cartón 0.737 · Plástico 0.454.
Pruebas de sistema con fotos reales: **27 de 30** correctas (métrica por foto,
no comparable con mAP). Latencia: modelo ~21 ms/imagen (GPU), API ~110 ms
promedio (P95 ~130 ms).

### Respaldo híbrido opcional (apagado por defecto)

`/predict` puede consultar una API multimodal externa **sólo** cuando el modelo
local no acepta ninguna detección o cuando su mejor confianza queda por debajo
de `UMBRAL_RESPALDO` (0,65 por defecto, nunca menor que `UMBRAL_CONFIANZA`).
El respaldo está apagado mientras no se definan `FALLBACK_VISION_API_KEY` y
`FALLBACK_VISION_MODEL`; en ese estado **no se envía ninguna imagen a terceros**.

- Proveedor: cualquier endpoint compatible con OpenAI Chat Completions
  (`POST {FALLBACK_VISION_API_URL}/chat/completions` con contenido `image_url`).
- La imagen se reescala a 1024 px y se reencodea a JPEG antes de enviarse.
- Timeout acotado a 8 s (`FALLBACK_VISION_TIMEOUT=6` por defecto) para caber en
  el límite de 10 s del frontend, más cuota por minuto y circuit breaker.
- La respuesta sólo acepta `Aluminio`, `Carton` o `Plastico` con confianza
  suficiente. Si el proveedor falla, el resultado local se mantiene y el error
  se informa sin registrar la clave ni el cuerpo de la respuesta.
- La API devuelve `origen_prediccion` (`local` o `respaldo`), el bloque
  `respaldo` y `latencia_local_ms`. La UI advierte cuando el material lo
  confirmó el servicio externo.
- Se activa por entorno; la clave **nunca** se escribe en el repositorio. Ver
  las variables en [`.env.example`](.env.example).

> Límite declarado: la ruta externa está implementada y probada con un
> proveedor simulado, pero **no se validó con una clave real** en esta entrega.
> La cifra oficial (`mAP@50 = 0,562`) corresponde al modelo local.

### Recomendaciones para la siguiente iteración

El dataset es privado y no está versionado, así que estas acciones se ejecutan
sobre la exportación de Roboflow antes de volver a entrenar:

1. **Separar por grupo, no al azar.** Fotos de la misma sesión o fotogramas
   consecutivos deben caer en la misma partición. La validación actual (61
   imágenes) es pequeña y un casi duplicado entre train y valid infla el
   resultado.
2. **Auditar el export antes de entrenar** con
   `python pruebas/auditar_dataset.py --dataset <carpeta> --salida informe.md`.
   Revisa duplicados exactos, casi duplicados entre splits, etiquetas inválidas
   y cajas pequeñas. El script no modifica el dataset ni sube imágenes.
3. **Priorizar Aluminio y Plástico reales.** Son las clases con menor mAP
   (0,493 y 0,454). El *oversampling* con volteo horizontal duplica píxeles,
   no agrega variedad; conviene sumar fotos nuevas con distintas luces,
   fondos y ángulos.
4. **Revisar etiquetas ambiguas.** Un objeto por foto, caja ajustada y sin
   mezclar cartón con papel o tetra pak. Las 485 conversiones de polígono a
   caja deben verificarse visualmente en una muestra.
5. **Congelar `test`.** Elegir hiperparámetros sólo con validación y reportar
   `test` una vez. Mantener la comparación contra `best.pt` y la misma métrica
   (`mAP@50` y `mAP@50-95`).
6. **Probar `imgsz` mayor o recortes** si la auditoría muestra muchas cajas
   menores a 32 px; no cambiar varias variables a la vez.

## Pruebas

```bash
# Backend (pytest + cobertura)
cd ecoscan-backend && venv\Scripts\python.exe -m pytest -q

# Frontend (Vitest)
cd ecoscan-frontend && npm run test:unit

# E2E (Cypress)
cd ecoscan-frontend && npm run test:e2e

# Pruebas de humo del modelo con fotos reales
cd ecoscan-backend && venv\Scripts\python.exe pruebas\probar_modelo.py

# Auditoría del dataset exportado (no modifica archivos ni usa red)
cd ecoscan-backend && python pruebas\auditar_dataset.py --dataset <carpeta_roboflow>
```

La CI (`../.github/workflows/ci.yml`, en la raíz) corre pytest con cobertura y
`pip-audit` en backend; en frontend corre `build`, `test:unit` y `npm audit`, en ese
orden (PR 1, `092fc88`).

## Seguridad

Nunca subir claves al repositorio. Las credenciales de MySQL y los secretos van
en `.env` (ignorado por Git y por los `.dockerignore`); la API key de Roboflow
se inyecta por variable de entorno o en los Secretos de Colab. Ver `.env.example`.

Cuaderno de entrenamiento (Google Colab):
<https://colab.research.google.com/drive/1lK_ocnGYREm0CQUcNi4YHa4032lnwtAo>.
El 19-11-2026 retiré una clave literal que aparecía en la celda de entrenamiento y
ajusté la conclusión para exigir también `mAP@50 ≥ 0,65` en `test`. La clave debe
rotarse (REC-64 / REC-122). Las salidas guardadas del cuaderno no coinciden con la
iteración final (0.562), así que no se usan para afirmar que se alcanzó la meta. El detalle está en el
cuaderno de Colab y en `docs/crisp-dm/`; las salidas guardadas de la carpeta
`EVIDENCIA_ECOLEARN_ACTUALIZADA_2026-11-19/` no están versionadas en el repo.

El 19-11-2026 hice una segunda iteración en la misma GPU T4 (YOLO11n, 100 épocas,
`patience=20`): mAP@50 **0.622 en validación y 0.527 en test**, con latencia
PyTorch 12,9 ms y ONNX 129,6 ms. Como no supera la cifra oficial (0.562) ni la
meta (0.65), la tabla y la presentación siguen con esos valores. El registro está en el cuaderno de Colab; no
hay un archivo versionado con esa ruta dentro del repositorio.

## Equipo y gestión

Jira: tablero **EcoLearn** (proyecto **REC**). Ramas: `main` (estable), `develop`,
`feature/<ticket>`. Commits: `REC-xx: descripción corta`.

Repo público: <https://github.com/WiChanillao/Capstone_007>. En `main` están
tanto las evidencias de Fase 1 y Fase 2 (guías, diarios, PPT, CRISP-DM,
requisitos, BPMN, SQL e informe de pruebas), ahora en las carpetas `Fase 1/` y
`Fase 2/` de la raíz, como el código de la app, Docker Compose, CI y los
scripts. El historial original se integró sin borrarlo; el notebook de Fase 2
publicado usa variables de entorno para la API key de Roboflow.
