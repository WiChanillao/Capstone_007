# Capstone 007 — EcoLearn Chile / EcoScan

Proyecto de título organizado por etapas. El recorrido se lee de arriba abajo:
**Fase 1 → Fase 2 → Fase 3**. La implementación vigente y la entrega final
están en [`Fase 3/`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/).

## Progreso por etapas

| Etapa | Carpeta | Qué contiene | Estado |
|---|---|---|---|
| 1 — Definición | [`Fase 1/`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%201/) | Guía y formatos del proyecto, autoevaluaciones, diarios y presentación de definición | Entregable histórico, conservado sin cambios |
| 2 — Desarrollo | [`Fase 2/`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%202/) | Guías, diarios, arquitectura, SQL y CRISP-DM originales | Entregable histórico; la fuente vigente de requisitos está en Fase 3 |
| 3 — Implementación y entrega | [`Fase 3/`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/) | Código, Docker, documentación canónica, auditoría Jira, pruebas y presentación final | **Vigente** |

Cada etapa tiene su propio `README.md` de entrada. Las carpetas `Fase 1` y
`Fase 2` se elevaron a la raíz desde `Fase 3/` sin reescribir el historial:
Git las registra como renombrados en commits nuevos.

## Estructura

```text
.github/                 CI de GitHub Actions (permanece en la raíz)
Fase 1/                  Definición del proyecto (entregables originales)
Fase 2/                  Desarrollo y evidencia histórica
Fase 3/
├── ecoscan-backend/     API FastAPI, YOLO11n, MySQL y pruebas
├── ecoscan-frontend/    App React + Vite + Tailwind (Menú Principal + 4 módulos)
├── docs/                Documentación canónica, requisitos, BPMN, pruebas, auditoría Jira
├── docs/evidencia/      Ejecuciones y capturas de la app (capturas/)
├── docs/pruebas/        Matriz oficial de pruebas (Excel, 97 casos + 161 tickets) y evidencia visual (evidencia_visual/)
├── docker/              Scripts de inicialización de MySQL
├── scripts/             Arranque reproducible y verificación Docker
├── .vscode/             Configuración: abre la carpeta Fase 3 en VS Code
├── docker-compose.yml   MySQL 8 + backend + frontend con healthchecks
└── README.md            Guía completa de instalación, uso y evidencia
```

`.gitignore` y `.gitattributes` permanecen en la raíz porque Git los aplica a
todo el repositorio. `.gitattributes` además indica a GitHub Linguist qué
archivos son evidencia o datos, para que el desglose de lenguajes refleje el
código real del proyecto.

## Acceso rápido

- **Alcance y documento general:** [`Fase 3/docs/DOCUMENTACION_GENERAL.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/DOCUMENTACION_GENERAL.md)
- Auditoría Jira vs. código (161 issues): [`Fase 3/docs/AUDITORIA_JIRA.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/AUDITORIA_JIRA.md)
- **Trazabilidad de datos y decisiones:** [`Fase 3/docs/TRAZABILIDAD_DATOS.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/TRAZABILIDAD_DATOS.md)
- **Entrega para evaluación:** [`Fase 3/docs/ENTREGA.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/ENTREGA.md)
- Guía completa: [`Fase 3/README.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/README.md)
- Arranque rápido: [`Fase 3/INICIO_RAPIDO.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/INICIO_RAPIDO.md)
- Presentación final: [`Fase 3/docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx)
- Repo: <https://github.com/WiChanillao/Capstone_007>
- **Atención a la retroalimentación docente:** [`Fase 3/docs/entregables/README.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/entregables/README.md)
- **Archivos por nombre literal para verificación por batch:** [`Fase 3/entregables/`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/entregables/) (`.md` y `.docx`)
- **Alcance MVP explicado:** [`PRODUCT_VISION.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/entregables/PRODUCT_VISION.md#alcance-mvp)

## Descripción y tecnologías

EcoLearn Chile / EcoScan es una PWA académica: el visitante sube una foto, un modelo
YOLO11n detecta **Aluminio, Cartón o Plástico**, FastAPI devuelve instrucciones y guarda
el análisis en MySQL 8. Incluye mapa de puntos limpios, simulador de impacto y desafío
verde. No hay login, cuentas ni panel administrativo.

| Capa | Tecnologías |
|---|---|
| Frontend | React 19, Vite 8, Tailwind 3, PWA, Leaflet/OpenStreetMap |
| Backend | FastAPI 0.165, Python 3.13, Ultralytics YOLO11n, PyMySQL/SQLAlchemy |
| Datos | MySQL 8, base `ecoscan`, 15 tablas |
| Entrega | Docker Compose (3 servicios con healthchecks), nginx, GitHub Actions |
| Calidad | pytest, Vitest, Cypress, `pip-audit`, `npm audit` |

## Integrantes y responsabilidades

Los nombres están en la diapositiva 1 de
[`EcoScan_Proyecto_Capstone_Ampliado.pptx`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx).
La distribución de responsabilidades se infiere de las asignaciones reales en
[`INVENTARIO_REC.csv`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/jira/INVENTARIO_REC.csv), no de un rol formal inventado:

| Integrante | Área con mayor evidencia en el tablero `REC` |
|---|---|
| Williams Felipe Chañillao Huenuqueo | Modelo y dataset: 14 de 15 issues de `REC-20` |
| Emanuel Leonardo Mejías Torres | Base de datos (`REC-21`), documentación y pruebas (`REC-24`) |
| Bruno Díaz Astudillo Alejandro | Backend (`REC-22`) y frontend (`REC-23`) |

La participación individual también está acreditada con nueve diarios de reflexión
versionados entre Fase 1, Fase 2 y Fase 3; ver
[`RETROSPECTIVAS.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/entregables/RETROSPECTIVAS.md).

## Metodología

La guía de Fase 1 declara **Scrum** (sección 5) y la Fase 2 incorpora **CRISP-DM** para el
trabajo de datos. El tablero `REC` conserva 161 issues, 5 épicas y sprints 1–4. La
presentación final describe la adopción como **Scrumban parcial**: no hay evidencia de
control de WIP ni de medición de tiempo de ciclo. Detalle y justificación en
[`METODOLOGIA.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/entregables/METODOLOGIA.md).

## Ejecución local y pruebas

```bash
cd Fase 3
copy .env.example .env        # definir credenciales propias
docker compose up --build -d
docker compose ps             # 3 servicios "healthy"
```

Pruebas: `pytest` en `ecoscan-backend`, `npm run test:unit` y `npm run test:e2e` en
`ecoscan-frontend`. Guía completa en [`Fase 3/README.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/README.md) y evidencia en
[`PRUEBAS.md`](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/entregables/PRUEBAS.md).
