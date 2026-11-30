# Respuesta a las 17 observaciones de retroalimentación — EcoLearn / EcoScan

**Fecha:** 30-11-2026
**Repositorio:** <https://github.com/WiChanillao/Capstone_007> — rama `main`
**Índice detallado:** [`docs/entregables/README.md`](../docs/entregables/README.md)
**Verificador del paquete:** [`verificar_entregables.bat`](verificar_entregables.bat)

Regla aplicada: **no se inventaron servicios, funcionalidades ni evidencia**. Cuando el
docente indicó que un artefacto "No" existía, se creó un documento con el nombre literal que
consolida evidencia real ya versionada. La evidencia histórica se conservó.

Cada ítem se entrega en **`.md` y `.docx`** en esta misma carpeta, salvo el ítem 9, que es el
`README.md` raíz ampliado.

| # | Observación del profesor | Archivo entregado | Evidencia real en GitHub |
|---:|---|---|---|
| 1 | **Sí.** 5 de 6 elementos identificados en la Guía 1.5; no se identifica alcance MVP | [`Documento de Inicio de Proyecto.md`](Documento%20de%20Inicio%20de%20Proyecto.md) / [`.docx`](Documento%20de%20Inicio%20de%20Proyecto.docx) | [Guía 1.5 §§1–5](../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx); [PPT Fase 1](../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx) diapositivas 2–3, 5, 6 y 15; [alcance MVP en PRODUCT_VISION.md](PRODUCT%20Vision.md#alcance-mvp) |
| 2 | **Sí.** Se nombra la metodología pero casi no se justifica | [`Metodologia.md`](Metodologia.md) / [`.docx`](Metodologia.docx) | [Guía 1.5 §5](../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx); [Crisp-DM notebook](../docs/crisp-dm/CrispDM_Ecolearn.ipynb); [161 issues y sprints](../docs/jira/INVENTARIO_REC.csv); [revisión de pauta](../docs/REVISION_PAUTA_APT.md) |
| 3 | **Sí.** Existe y tiene contenido | [`Product Vision.md`](Product%20Vision.md) / [`.docx`](Product%20Vision.docx) | [PPT Fase 1](../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx) diapositivas 1, 5, 6, 15 y 18; [informe de visión por computador citado por el profesor](../../Fase%202/Evidencia/Informe%20de%20pruebas%20EcoLearn%20base%20de%20datos,%20API%20y%20modelo%20de%20visi%C3%B3n.docx); texto canónico en [`PRODUCT_VISION.md`](../docs/entregables/PRODUCT_VISION.md) |
| 4 | **No.** No se encontró en el repositorio | [`Product Backlog.md`](Product%20Backlog.md) / [`.docx`](Product%20Backlog.docx) | [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv): 161 issues y 5 épicas (`REC-20`…`REC-24`); [auditoría §4](../docs/AUDITORIA_JIRA.md); [backlog propuesto §7](../docs/jira/BACKLOG_PROPUESTO.md) |
| 5 | **No.** Solo mencionado o comprometido en Fase 1 | [`Sprint Backlog.md`](Sprint%20Backlog.md) / [`.docx`](Sprint%20Backlog.docx) | Columna `sprint` de [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv) (Sprint 1 a Sprint 4 – histórico); [presentación final](../docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx); [revisión de pauta](../docs/REVISION_PAUTA_APT.md) |
| 6 | **No.** No se encontró en el repositorio | [`Definition of Done.md`](Definition%20of%20Done.md) / [`.docx`](Definition%20of%20Done.docx) | [Criterios de aceptación reales](../docs/jira/CRITERIOS_ACEPTACION.md); [plan de pruebas](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.md); [CI](../../.github/workflows/ci.yml) |
| 7 | **No.** No se encontró en el repositorio | [`Retrospectivas.md`](Retrospectivas.md) / [`.docx`](Retrospectivas.docx) | `REC-61` en [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv); 9 diarios individuales de Fase 1, 2 y 3; [presentación final](../docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx) |
| 8 | **N/A.** No aplica: la metodología declarada es Scrum | [`SRS.md`](SRS.md) / [`.docx`](SRS.docx) | [`EcoScan_Requisitos_Funcionales.xlsx`](../docs/requisitos/EcoScan_Requisitos_Funcionales.xlsx): 60 RF + 40 RNF; [trazabilidad de datos](../docs/TRAZABILIDAD_DATOS.md); matriz oficial de 97 casos |
| 9 | **Sí, incompleto.** Faltaban descripción, tecnologías, ejecución local, integrantes/roles y metodología | [`README.md` raíz ampliado](../../README.md) y esta tabla | [`README.md`](../../README.md) con descripción, tecnologías, integrantes/responsabilidades, metodología y ejecución; [índice de Fase 3](../README.md) |
| 10 | **Sí.** Existe y tiene contenido | [`Arquitectura.md`](Arquitectura.md) / [`.docx`](Arquitectura.docx) | [`ARQUITECTURA.md`](../docs/ARQUITECTURA.md) (fuente canónica); [diagrama actualizado](../docs/Arquitectura_EcoLearn_actualizada.png); [PNG histórico de Fase 2](../../Fase%202/Evidencia/Arquitectura_EcoLearn.png); [flujo CI/CD](../../Fase%202/Evidencia/Procesos%20fotos/13_CICD_Despliegue_Monitoreo.png) |
| 11 | **Sí, pero solo scripts SQL; faltaba diagrama ER/documento** | [`Modelo de Datos.md`](Modelo%20de%20Datos.md) / [`.docx`](Modelo%20de%20Datos.docx) | [`01_schema.sql`](../docker/mysql/init/01_schema.sql) (15 tablas) y [`02_seed.sql`](../docker/mysql/init/02_seed.sql); [DOCX histórico](../docs/modelo-datos/EcoScan_Modelo_de_Datos_Logico_y_Relacional.docx) y [diagrama relacional](../docs/modelo-datos/diagrama_relacional.png) |
| 12 | **No.** No se encontraron diagramas UML | [`Diagramas UML.md`](Diagramas%20UML.md) / [`.docx`](Diagramas%20UML.docx) | Casos de uso, clases y secuencia derivados de [`main.py`](../ecoscan-backend/main.py), [`rutas_db.py`](../ecoscan-backend/rutas_db.py), [`App.jsx`](../ecoscan-frontend/src/App.jsx) y [`01_schema.sql`](../docker/mysql/init/01_schema.sql); BPMN 2.0 vigente en [`bpmn/v3/`](../docs/bpmn/v3/README.md) |
| 13 | **No.** Solo mencionados o comprometidos en Fase 1 | [`Requisitos No Funcionales.md`](Requisitos%20No%20Funcionales.md) / [`.docx`](Requisitos%20No%20Funcionales.docx) | Hoja RNF del [XLSX de requisitos](../docs/requisitos/EcoScan_Requisitos_Funcionales.xlsx) (`RNF-01`…`RNF-40`); casos `CP-29`…`CP-39` del [plan de pruebas](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.md); [criterios de aceptación](../docs/jira/CRITERIOS_ACEPTACION.md); [evidencia Docker](../docs/evidencia/EVIDENCIA_DOCKER.md) |
| 14 | **No.** Solo mencionado o comprometido en Fase 1 | [`Docker.md`](Docker.md) / [`.docx`](Docker.docx) | [`docker-compose.yml`](../docker-compose.yml), Dockerfiles de [backend](../ecoscan-backend/Dockerfile) y [frontend](../ecoscan-frontend/Dockerfile), [`nginx.conf`](../ecoscan-frontend/nginx.conf); [EVIDENCIA_DOCKER.md](../docs/evidencia/EVIDENCIA_DOCKER.md) con `docker-compose-ps.txt`, `health.txt`, `frontend.txt` y `usuarios_no_root.txt` |
| 15 | **No.** Solo mencionado o comprometido en Fase 1 | [`Pruebas.md`](Pruebas.md) / [`.docx`](Pruebas.docx) | [Matriz oficial de 97 casos](../docs/pruebas/MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx); [plan de pruebas](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.md); [resultado pytest](../docs/evidencia/pytest.txt); [test_main.py](../ecoscan-backend/tests/test_main.py); [test_rutas_db.py](../ecoscan-backend/tests/test_rutas_db.py); [App.test.jsx](../ecoscan-frontend/src/App.test.jsx); [app.cy.js](../ecoscan-frontend/cypress/e2e/app.cy.js); [CI](../../.github/workflows/ci.yml) |
| 16 | **Parcial.** Guía de instalación/configuración, no manual completo | [`Manual Tecnico.md`](Manual%20Tecnico.md) / [`.docx`](Manual%20Tecnico.docx) | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) (fuente única de alcance); [`INICIO_RAPIDO.md`](../INICIO_RAPIDO.md); [`COMO_EJECUTAR.md`](../COMO_EJECUTAR.md); [`ARQUITECTURA.md`](../docs/ARQUITECTURA.md); endpoints reales de `main.py` y `rutas_db.py` |
| 17 | **Sí, pero dentro de otro documento** | [`Innovacion.md`](Innovacion.md) / [`.docx`](Innovacion.docx) | [PPT Fase 1](../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx) diapositivas 6, 15 y 18; [diario de Bruno Díaz Fase 1](../../Fase%201/Diaz_Bruno_1.2_APT122_DiarioReflexionFase1.docx); [trazabilidad de datos](../docs/TRAZABILIDAD_DATOS.md) |

## Resumen para defender

- **8 ítems marcados "No":** 4, 5, 6, 7, 12, 13, 14 y 15. Todos tienen archivo propio.
- **6 ítems marcados "Sí, pero incompletos/parcial":** 1, 2, 9, 11, 16 y 17. Todos quedaron reforzados.
- **2 ítems marcados "Sí":** 3 y 10. Se consolidó su contenido real.
- **1 ítem marcado "N/A" (SRS):** se entregó igual para evitar confusión con Scrum.

## Verificación

1. Ejecutar [`verificar_entregables.bat`](verificar_entregables.bat): **todos los archivos están presentes** (34 archivos: 17 `.md` + 17 `.docx`, más el README raíz).
2. Enlaces Markdown del repositorio: **776 revisados, 0 rotos**.
3. `git diff --check`: sin salida. Repo sincronizado con `origin/main`: `0 0`.
4. CI: run #62 y #64 en verde; run #65 (commit `05ac26b`) en ejecución al momento de la consulta.
5. Nota de renderizado: el diagrama de casos de uso usa `flowchart` de Mermaid en lugar de
   `usecaseDiagram`, porque ese bloque mostraba el icono de error ("unicornio") en GitHub y no
   dibujaba nada. La semántica de casos de uso se conserva.

## Alcance y deuda técnica declarada

Esto **no está en la retroalimentación de la imagen**, pero se declara para no presentarlo como
cumplido: `mAP@50 = 0,562` frente a la meta `≥ 0,65` (`REC-63`); UAT/SUS no ejecutada
(`REC-18`, `REC-70`); CORS de producción abierto (`REC-105`); 25 puntos limpios externos sin
validar (`REC-155`, `REC-156`); sin login, roles, cuentas, panel B2B, PostGIS, Redis, colas ni
despliegue automático; sin evidencia de WIP/tiempo de ciclo.
