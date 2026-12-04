# Manual técnico — EcoLearn Chile / EcoScan

**Estado:** manual técnico operativo del prototipo académico. Complementa, no reemplaza, la
[fuente única de alcance](../docs/DOCUMENTACION_GENERAL.md).

## 1. Stack y mapa de código

| Capa | Tecnología | Archivos principales |
|---|---|---|
| Cliente | React 19 + Vite + Tailwind (PWA) | [`ecoscan-frontend/src/`](../ecoscan-frontend/src/), [`vite.config.js`](../ecoscan-frontend/vite.config.js) |
| Proxy | nginx:alpine, `/api/` → `backend:8000` | [`nginx.conf`](../ecoscan-frontend/nginx.conf) |
| API | FastAPI 0.165.0, Python 3.13 | [`main.py`](../ecoscan-backend/main.py), [`rutas_db.py`](../ecoscan-backend/rutas_db.py) |
| Modelo | Ultralytics YOLO11n, `best.pt`, 3 clases | [`best.pt`](../ecoscan-backend/best.pt), [`../crisp-dm/`](../docs/crisp-dm/) |
| Datos | MySQL 8, base `ecoscan`, 15 tablas | [`01_schema.sql`](../docker/mysql/init/01_schema.sql), [`02_seed.sql`](../docker/mysql/init/02_seed.sql) |
| Entrega | Docker Compose + GitHub Actions | [`docker-compose.yml`](../docker-compose.yml), [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) |

La arquitectura canónica, con diagrama de componentes y de secuencia, está en
[`ARQUITECTURA.md`](../docs/ARQUITECTURA.md). Los diagramas UML de gestión están en
[`DIAGRAMAS_UML.md`](../docs/entregables/DIAGRAMAS_UML.md).

## 2. Instalación

Ver [`INICIO_RAPIDO.md`](../INICIO_RAPIDO.md), [`COMO_EJECUTAR.md`](../COMO_EJECUTAR.md) y
[`DOCKER.md`](../docs/entregables/DOCKER.md). Resumen:

```bash
cd Fase 3
copy .env.example .env        # definir credenciales propias
docker compose up --build -d
docker compose ps             # 3 servicios "healthy"
```

Puertos: MySQL `127.0.0.1:3307`, backend `8000`, frontend `5173`. No hay login: la sesión
es un UUID anónimo en `localStorage` (`ecolearn_id_sesion`).

## 3. API

| Método | Ruta | Uso |
|---|---|---|
| `POST` | `/predict` | Imagen + `id_sesion` opcional; devuelve detecciones e instrucciones |
| `GET` | `/health` | Estado del servicio, MySQL y modelo activo |
| `GET` | `/version`, `/v1/models`, `/v1/models/{id}` | Versión y metadatos del modelo |
| `GET` | `/db/materiales`, `/db/comunas`, `/db/puntos`, `/db/banners` | Catálogos |
| `GET` | `/db/impacto`, `/db/habitos`, `/db/simulador` | Impacto y módulos educativos |
| `GET/POST` | `/db/sesiones`, `/db/inferencias` | Sesiones e inferencias persistidas |
| `POST` | `/db/mantenimiento/retencion` | Anonimiza a 6 meses y elimina a 12; **no está programado** |

El detalle completo de los 14 endpoints `/db` está en
[`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §8. Las consultas son
parametrizadas; CORS se configura por entorno, sin comodín.

## 4. Flujo de una predicción

1. El frontend reduce la imagen y envía `POST /predict`.
2. El backend valida MIME, 10 MB, 8000×8000 y EXIF; calcula nitidez.
3. YOLO11n infiere con un único umbral global `0,50` para las 3 clases.
4. Si hay detecciones, se registran `sesion`, `escaneos` e `inferencia` en MySQL.
5. El frontend muestra material, confianza e instrucciones; el impacto se recalcula desde
   los últimos 30 días de `ecoscan.escaneos`.

Errores controlados: `400` archivo inválido, `413` demasiado grande, `422` campo faltante,
`429` rate limit. Contrato: `codigo`, `mensaje`, `campo`. Ver
[`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §5.

## 5. Base de datos

15 tablas: `banner_impacto`, `comuna`, `contenedor`, `escaneos`, `habito`,
`habito_cumplido`, `inferencia`, `instruccion`, `item_simulador`, `material`,
`paso_instruccion`, `punto_limpio`, `punto_material`, `recurso_externo`, `sesion`.
Relaciones y diccionario en [`MODELO_DE_DATOS.md`](../docs/entregables/MODELO_DE_DATOS.md).

## 6. Configuración

Solo nombres de variables; **no hay valores reales versionados**:

- Stack: `MYSQL_ROOT_PASSWORD`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`/`MYSQL_DB`, `MYSQL_HOST`,
  `MYSQL_PORT`, `MYSQL_HOST_PORT`, `BACKEND_MYSQL_HOST`.
- Backend: `CORS_ORIGINS`, `LIMITE_PREDICT_MINUTO`, `RED_PROXY_CONFIABLE`,
  `UMBRAL_CONFIANZA=0,50`, `UMBRAL_NITIDEZ=50`, `MODEL_PATH`, `DATASET_VERSION`,
  `DIRECTORIO_BACKUPS`.
- Frontend: `VITE_API_URL` (por defecto `/api`).
- Entrenamiento: `ROBOFLOW_API_KEY`, inyectada por entorno o Secretos de Colab.

Plantillas: [`.env.example`](../.env.example) y
[`ecoscan-backend/.env.example`](../ecoscan-backend/.env.example).

## 7. Pruebas y CI

Ver [`PRUEBAS.md`](../docs/entregables/PRUEBAS.md). La CI ejecuta pytest + cobertura + `pip-audit` en backend y
`build` → `test:unit` → `npm audit` en frontend.

## 8. Solución de problemas

| Síntoma | Revisión |
|---|---|
| `docker compose up` falla por contraseña | Definir `MYSQL_ROOT_PASSWORD` en `.env` |
| Puerto 8000/5173 ocupado | Detener procesos locales antes de levantar Compose |
| `/health` en `degraded` | MySQL no disponible; el estado degradado es esperado, no un error de código |
| Sin detecciones en una foto borrosa | El umbral es global `0,50`; no hay niveles "Posible" en `main` |
| Cambios de interfaz no visibles | La PWA usa `autoUpdate` y `cleanupOutdatedCaches` (`REC-157`) |
| Datos perdidos | Comprobar si se ejecutó `docker compose down -v` |

## 9. Evidencia y deuda

- Evidencia de ejecución: [`evidencia/`](../docs/evidencia/).
- Trazabilidad: [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md).
- Deuda: [`DECISIONES.md`](../docs/DECISIONES.md) y
  [`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §5.

No están implementados login, panel B2B, PostGIS, Redis, colas, umbrales por clase ni
despliegue automático. No se presenten como parte del manual de uso.

## 10. Operación, registros y respaldos

### Operación diaria del entorno local

Ejecutar desde `Fase 3/`:

```powershell
docker compose up -d
docker compose ps
Invoke-RestMethod http://127.0.0.1:8000/health
```

Antes de una demostración, verificar que MySQL, backend y frontend estén saludables,
`mysql_conectado` sea `true`, el modelo activo sea `best.pt` y la interfaz cargue en
`http://127.0.0.1:5173/`. Si algo falla, revisar los registros:

```powershell
docker compose logs --tail 100 backend
docker compose logs --tail 100 frontend
docker compose logs --tail 100 mysql
```

Para detener los servicios sin borrar la base de datos:

```powershell
docker compose down
```

No usar `docker compose down -v` para una detención normal: elimina el volumen de MySQL.

### Respaldo manual de MySQL

El script [`respaldar_mysql.py`](../ecoscan-backend/respaldar_mysql.py) ejecuta
`mysqldump` y comprime el resultado. **No programa respaldos automáticos**. En PowerShell,
desde `Fase 3/`, configurar credenciales localmente (no copiarlas a documentación ni Git):

```powershell
$env:MYSQL_HOST = "127.0.0.1"
$env:MYSQL_PORT = "3307"
$env:MYSQL_USER = "root"
$env:MYSQL_PASSWORD = "<contraseña local>"
$env:MYSQL_DB = "ecoscan"
python .\ecoscan-backend\respaldar_mysql.py
```

El resultado esperado comienza con `RESPALDO_OK`; por defecto queda en
`ecoscan-backend/backups/`. Comprobar que el archivo `.sql.gz` existe y tiene tamaño
mayor que cero. Guardar una copia fuera del equipo de desarrollo. La programación diaria,
la retención y la recuperación automatizada no están configuradas en esta entrega.

### Restauración controlada

La restauración puede sobrescribir información. Hacerla únicamente con autorización y
sobre un entorno de prueba aislado; no probarla sobre datos que se deban conservar. Con
`gzip` y el cliente `mysql` disponibles (por ejemplo, Git Bash/WSL), cargar el volcado
usando el puerto publicado:

```bash
gzip -dc ecoscan_YYYY-MM-DD.sql.gz | mysql -h 127.0.0.1 -P 3307 -u root -p ecoscan
```

Ingresar la contraseña cuando el cliente la solicite. Después, revisar las tablas y
ejecutar `GET /health`. La restauración no se declara probada en producción; documentar
fecha, entorno, archivo restaurado y resultado de cada ejercicio de recuperación.

### Diagnóstico de API y límites operativos

- `GET /health`: confirma estado del proceso, conexión MySQL y modelo activo.
- `GET /docs`: documentación interactiva disponible en el entorno local.
- `POST /predict`: acepta una imagen y un `id_sesion` opcional; aplicar los límites de
  formato y tamaño descritos en la sección 4.
- `400 IMAGEN_BORROSA`: probar con una imagen más nítida; no indica por sí solo caída del
  servicio.
- `429`: respetar el límite por IP y esperar antes de reintentar.
- El proyecto no dispone de dominio de producción, SLA ni respaldos programados. No
  exponer las credenciales locales ni habilitar acceso público basándose solo en esta guía.
