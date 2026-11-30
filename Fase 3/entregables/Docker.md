# Docker — guía operativa verificable

**Estado:** documento operativo. La evidencia de ejecución está en
[`EVIDENCIA_DOCKER.md`](../docs/evidencia/EVIDENCIA_DOCKER.md); este archivo la ordena.

## Archivos del stack

| Archivo | Función |
|---|---|
| [`docker-compose.yml`](../docker-compose.yml) | 3 servicios: `mysql`, `backend`, `frontend`, con healthchecks y red interna |
| [`ecoscan-backend/Dockerfile`](../ecoscan-backend/Dockerfile) | Imagen Python 3.13-slim, usuario no root `appuser` |
| [`ecoscan-frontend/Dockerfile`](../ecoscan-frontend/Dockerfile) | Build Vite + nginx:alpine, usuario no root `nginx` |
| [`ecoscan-frontend/nginx.conf`](../ecoscan-frontend/nginx.conf) | Proxy `/api/` → `backend:8000`, `client_max_body_size 12m` |
| [`docker/mysql/init/01_schema.sql`](../docker/mysql/init/01_schema.sql) | 15 tablas de `ecoscan` |
| [`docker/mysql/init/02_seed.sql`](../docker/mysql/init/02_seed.sql) | Datos iniciales: 48 escaneos, 3 ítems, 4 materiales, 35 puntos |
| [`.env.example`](../.env.example) | Plantilla; **no** contiene valores reales |

## Arranque

Ejecutar desde `Fase 3/`:

```bash
copy .env.example .env        # editar credenciales propias
docker compose up --build -d
docker compose ps             # los 3 servicios deben estar "healthy"
```

`MYSQL_ROOT_PASSWORD` y `MYSQL_PASSWORD` son obligatorias: el compose falla con
`Definir MYSQL_ROOT_PASSWORD en .env` si falta la contraseña root. No hay valores por
defecto versionados.

| Servicio | Publicado en host | Interno |
|---|---|---|
| MySQL | `127.0.0.1:3307` | `3306` |
| Backend | `127.0.0.1:8000` | `8000` |
| Frontend | `127.0.0.1:5173` | `8080` (nginx) |

App: <http://localhost:5173/> · API: <http://127.0.0.1:8000/> · Docs: `/docs`.

Para detener sin borrar datos: `docker compose down`. `docker compose down -v` elimina los
volúmenes y solo se usa si se decide reconstruir desde cero.

## Evidencia de verificación

| Comprobación | Archivo |
|---|---|
| Los 3 servicios `healthy` | [`docker-compose-ps.txt`](../docs/evidencia/docker-compose-ps.txt) |
| Healthchecks, puertos y variables | [`EVIDENCIA_DOCKER.md`](../docs/evidencia/EVIDENCIA_DOCKER.md) §§3 y 6 |
| Usuarios no root | [`usuarios_no_root.txt`](../docs/evidencia/usuarios_no_root.txt) |
| `/health` con MySQL y `best.pt` | [`health.txt`](../docs/evidencia/health.txt) |
| Frontend responde 200 | [`frontend.txt`](../docs/evidencia/frontend.txt) |
| Captura real de Docker Desktop | [`ESTRUCTURA_PROYECTO_DOCKER.png`](../docs/ESTRUCTURA_PROYECTO_DOCKER.png) |
| Prueba desde cero (`down -v` + `up --build`) | [`EVIDENCIA_DOCKER.md`](../docs/evidencia/EVIDENCIA_DOCKER.md) §8 |
| Casos de prueba Docker de la matriz oficial | 6 casos en [`MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx`](../docs/pruebas/MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx) |

## Problemas frecuentes

- **Puerto ocupado:** detener backend/frontend locales antes de levantar el compose; los
  puertos 8000 y 5173 deben quedar libres.
- **Falta `.env`:** copiar la plantilla y definir las contraseñas; no subir el `.env` real.
- **`down -v` borra datos:** usar `docker compose down` si solo se quiere apagar.
- **CORS en producción:** no se resuelve con `*`; la deuda `REC-105` sigue abierta hasta
  definir el dominio real. Ver [`REQUISITOS_NO_FUNCIONALES.md`](../docs/entregables/REQUISITOS_NO_FUNCIONALES.md).
