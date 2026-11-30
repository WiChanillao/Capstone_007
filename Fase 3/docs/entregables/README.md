# Respuesta a la retroalimentación docente — EcoLearn / EcoScan

**Fecha:** 30-11-2026
**Fuente de la retroalimentación:** imagen `retroalimentacion.png` revisada tras la presentación.
**Regla aplicada:** no se inventan servicios ni funcionalidades. Cuando el docente pidió un
archivo que no existía con ese nombre, se crea un **documento de organización/consolidación**
que apunta a evidencia real ya versionada. La evidencia histórica se conserva.

La tabla siguiente es el índice canónico de respuesta. Los dictámenes de la columna
"Retroalimentación recibida" son los que aparecen en la imagen; la columna "Evidencia en
GitHub" describe lo que efectivamente está rastreado en `main`.

| # | Ítem revisado | Retroalimentación recibida | Evidencia en GitHub | Documento de respuesta |
|---:|---|---|---|---|
| 1 | Documento de inicio de proyecto | **Sí.** 5 de 6 elementos identificados en la Guía 1.5; no se identifica alcance MVP | [`Fase 1/1.5_GuiaEstudiante_Fase 1_Definicion Proyecto APT.docx`](../../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx) §§1–5. Las secciones 6–8 quedaron como plantilla vacía | [`METODOLOGIA.md`](METODOLOGIA.md) y [alcance MVP en `PRODUCT_VISION.md`](PRODUCT_VISION.md#alcance-mvp) |
| 2 | Metodología declarada y justificada | **Sí.** Se nombra la metodología pero casi no se justifica | Mismo DOCX §5; informe de Fase 2 §3; [`INVENTARIO_REC.csv`](../jira/INVENTARIO_REC.csv) con sprints históricos | [`METODOLOGIA.md`](METODOLOGIA.md) |
| 3 | Product Vision | **Sí.** Existe y tiene contenido | [`EcoScan_Proyecto_Capstone_Ampliado.pptx`](../../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx) diapositivas 1, 5, 6, 15 y 18; [`Informe de pruebas EcoLearn base de datos, API y modelo de visión.docx`](../../../Fase%202/Evidencia/Informe%20de%20pruebas%20EcoLearn%20base%20de%20datos,%20API%20y%20modelo%20de%20visi%C3%B3n.docx) | [`PRODUCT_VISION.md`](PRODUCT_VISION.md) |
| 4 | Product Backlog | **No.** No se encontró en el repositorio | [`INVENTARIO_REC.csv`](../jira/INVENTARIO_REC.csv): 161 issues y 5 épicas (`REC-20`…`REC-24`); [`BACKLOG_PROPUESTO.md`](../jira/BACKLOG_PROPUESTO.md) §7 | [`PRODUCT_BACKLOG.md`](PRODUCT_BACKLOG.md) |
| 5 | Sprint Backlog | **No.** Solo mencionado o comprometido en Fase 1 | Columna `sprint` de [`INVENTARIO_REC.csv`](../jira/INVENTARIO_REC.csv) y diapositiva 9 de la presentación final | [`SPRINT_BACKLOG.md`](SPRINT_BACKLOG.md) |
| 6 | Definition of Done | **No.** No se encontró en el repositorio | Criterios reales en [`CRITERIOS_ACEPTACION.md`](../jira/CRITERIOS_ACEPTACION.md), plan de pruebas y CI | [`DEFINITION_OF_DONE.md`](DEFINITION_OF_DONE.md) |
| 7 | Retrospectivas | **No.** No se encontró en el repositorio | `REC-61` en el inventario, 9 diarios individuales versionados y diapositiva 10 de la presentación final | [`RETROSPECTIVAS.md`](RETROSPECTIVAS.md) |
| 8 | SRS (especificación de requisitos) | **N/A.** No aplica: la metodología declarada es Scrum | [`EcoScan_Requisitos_Funcionales.xlsx`](../requisitos/EcoScan_Requisitos_Funcionales.xlsx): 60 RF + 40 RNF | [`SRS.md`](SRS.md) |
| 9 | README del repositorio | **Sí, incompleto.** Faltaban descripción, tecnologías, ejecución local, integrantes/roles, metodología | [`README.md` raíz](../../README.md), [`README.md` de Fase 3](../../README.md) y README por fase | README raíz ampliado + este índice |
| 10 | Arquitectura | **Sí.** Existe y tiene contenido | [`ARQUITECTURA.md`](../ARQUITECTURA.md), `Arquitectura_EcoLearn_actualizada.png` y PNG histórico de Fase 2 | [`../ARQUITECTURA.md`](../ARQUITECTURA.md) |
| 11 | Modelo de datos | **Sí, pero solo scripts SQL**; faltaba diagrama ER/documento | SQL de [`docker/mysql/init`](../../docker/mysql/init/01_schema.sql), DOCX y PNG en [`modelo-datos/`](../modelo-datos/) | [`MODELO_DE_DATOS.md`](MODELO_DE_DATOS.md) |
| 12 | Diagramas UML | **No.** No se encontraron diagramas UML | Diagramas Mermaid en [`ARQUITECTURA.md`](../ARQUITECTURA.md) y 14 modelos BPMN en [`bpmn/v3/`](../bpmn/v3/README.md) | [`DIAGRAMAS_UML.md`](DIAGRAMAS_UML.md) |
| 13 | Requisitos no funcionales | **No.** Solo mencionados o comprometidos en Fase 1 | Hoja RNF del XLSX de requisitos (RNF-01…RNF-40) y casos CP-29…CP-39 del plan de pruebas | [`REQUISITOS_NO_FUNCIONALES.md`](REQUISITOS_NO_FUNCIONALES.md) |
| 14 | Docker | **No.** Solo mencionado o comprometido en Fase 1 | [`docker-compose.yml`](../../docker-compose.yml), Dockerfiles, [`EVIDENCIA_DOCKER.md`](../evidencia/EVIDENCIA_DOCKER.md) | [`DOCKER.md`](DOCKER.md) |
| 15 | Pruebas | **No.** Solo mencionado o comprometido en Fase 1 | Suite pytest/Vitest/Cypress, CI y matriz oficial de 97 casos | [`PRUEBAS.md`](PRUEBAS.md) |
| 16 | Manual técnico | **Parcial.** Guía de instalación/configuración, no manual completo | [`COMO_EJECUTAR.md`](../../COMO_EJECUTAR.md), [`INICIO_RAPIDO.md`](../../INICIO_RAPIDO.md), README de Fase 3 | [`MANUAL_TECNICO.md`](MANUAL_TECNICO.md) |
| 17 | Innovación | **Sí, pero dentro de otro documento** | Diario de Fase 1 de Bruno Díaz y diapositivas 6, 15 y 18 del PPT de Fase 1 | [`INNOVACION.md`](INNOVACION.md) |

## Cómo leer este paquete

1. [`PRODUCT_VISION.md`](PRODUCT_VISION.md), [`PRODUCT_BACKLOG.md`](PRODUCT_BACKLOG.md) y
   [`SPRINT_BACKLOG.md`](SPRINT_BACKLOG.md) ordenan la gestión declarada en Fase 1 con el
   tablero REAL auditado en Fase 3.
2. [`SRS.md`](SRS.md), [`REQUISITOS_NO_FUNCIONALES.md`](REQUISITOS_NO_FUNCIONALES.md),
   [`MODELO_DE_DATOS.md`](MODELO_DE_DATOS.md) y [`DIAGRAMAS_UML.md`](DIAGRAMAS_UML.md)
   consolidan la documentación técnica sin duplicar la fuente de verdad.
3. [`DOCKER.md`](DOCKER.md), [`PRUEBAS.md`](PRUEBAS.md) y
   [`MANUAL_TECNICO.md`](MANUAL_TECNICO.md) responden la observación de que "solo estaba
   comprometido en Fase 1".
4. [`DEFINITION_OF_DONE.md`](DEFINITION_OF_DONE.md),
   [`RETROSPECTIVAS.md`](RETROSPECTIVAS.md) e [`INNOVACION.md`](INNOVACION.md) cierran los
   artefactos de metodología que no tenían archivo propio.

> **Fuente única de alcance:** [`../DOCUMENTACION_GENERAL.md`](../DOCUMENTACION_GENERAL.md).
> Si este paquete y un documento histórico difieren, prevalece la documentación general y
> la diferencia queda registrada en [`../AUDITORIA_JIRA.md`](../AUDITORIA_JIRA.md).
