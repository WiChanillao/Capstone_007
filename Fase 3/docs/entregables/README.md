# Respuesta a la retroalimentación docente — EcoLearn / EcoScan

**Fecha:** 30-11-2026

**Retroalimentación:** imagen `retroalimentacion.png`, revisada después de la presentación.

Revisé los 17 puntos en el repositorio. Donde no había un archivo con el nombre pedido, junté
la evidencia que ya existía en `main` y dejé el documento con ese nombre. No se agregaron
funciones ni resultados nuevos; el material histórico se conservó.

En la tabla, la retroalimentación va textual y la evidencia es lo que efectivamente está en `main`.

| # | Ítem revisado | Retroalimentación recibida | Evidencia en GitHub | Documento de respuesta |
|---:|---|---|---|---|
| 1 | Documento de inicio de proyecto | **Sí.** La revisión inicial señaló que faltaba el alcance MVP | [`Fase 1/1.5_GuiaEstudiante_Fase 1_Definicion Proyecto APT.docx`](../../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx) §§1–9: evidencia, plan y Gantt; §9 aclara el MVP de Fase 3 y lo distingue de la propuesta original | [`Documento de Inicio de Proyecto.md`](../../entregables/Documento%20de%20Inicio%20de%20Proyecto.md) y [alcance MVP en `Product Vision`](../../entregables/Product%20Vision.md#alcance-mvp) |
| 2 | Metodología declarada y justificada | **Sí.** Se nombra la metodología pero casi no se justifica | Mismo DOCX §5; informe de Fase 2 §3; [`INVENTARIO_REC.csv`](../jira/INVENTARIO_REC.csv) con sprints históricos | [`METODOLOGIA.md`](METODOLOGIA.md) |
| 3 | Product Vision | **Sí.** Existe y tiene contenido | [`EcoScan_Proyecto_Capstone_Ampliado.pptx`](../../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx) diapositivas 1, 5, 6, 15 y 18; [`Informe_de_pruebas_EcoScan.docx`](../pruebas/Informe_de_pruebas_EcoScan.docx) | [`PRODUCT_VISION.md`](PRODUCT_VISION.md) |
| 4 | Product Backlog | **No.** No se encontró en el repositorio | [`INVENTARIO_REC.csv`](../jira/INVENTARIO_REC.csv): 161 issues y 5 épicas (`REC-20`…`REC-24`); [`BACKLOG_PROPUESTO.md`](../jira/BACKLOG_PROPUESTO.md) §7 | [`PRODUCT_BACKLOG.md`](PRODUCT_BACKLOG.md) |
| 5 | Sprint Backlog | **No.** Solo mencionado o comprometido en Fase 1 | Columna `sprint` de [`INVENTARIO_REC.csv`](../jira/INVENTARIO_REC.csv) y diapositiva 9 de la presentación final | [`SPRINT_BACKLOG.md`](SPRINT_BACKLOG.md) |
| 6 | Definition of Done | **No.** No se encontró en el repositorio | Criterios reales en [`CRITERIOS_ACEPTACION.md`](../jira/CRITERIOS_ACEPTACION.md), plan de pruebas y CI | [`DEFINITION_OF_DONE.md`](DEFINITION_OF_DONE.md) |
| 7 | Retrospectivas | **No.** No se encontró en el repositorio | Observación atendida: acta consolidada a partir de los 9 diarios y de `REC-61`; no consta una reunión adicional. Véase la lámina 24 de la defensa completa. | [`RETROSPECTIVAS.md`](RETROSPECTIVAS.md) y [`ACTA_RETROSPECTIVA.md`](ACTA_RETROSPECTIVA.md) |
| 8 | SRS (especificación de requisitos) | **N/A.** No aplica: la metodología declarada es Scrum | [`EcoScan_Requisitos_Funcionales.xlsx`](../requisitos/EcoScan_Requisitos_Funcionales.xlsx): 60 RF + 40 RNF | [`SRS.md`](SRS.md) |
| 9 | README del repositorio | **Sí, incompleto.** Faltaban descripción, tecnologías, ejecución local, integrantes/roles y metodología | [`README.md` raíz](../../../README.md) ahora incorpora esos apartados y enlaza la defensa vigente de 41 láminas; [`README.md` de Fase 3](../../README.md) conserva la guía técnica | README raíz actualizado + [`README del repositorio.md`](../../entregables/README%20del%20repositorio.md) |
| 10 | Arquitectura | **Sí.** Existe y tiene contenido | [`ARQUITECTURA.md`](../ARQUITECTURA.md), `Arquitectura_EcoLearn_actualizada.png` y PNG histórico de Fase 2 | [`../ARQUITECTURA.md`](../ARQUITECTURA.md) |
| 11 | Modelo de datos | **Sí, pero solo scripts SQL**; faltaba diagrama ER/documento | SQL de [`docker/mysql/init`](../../docker/mysql/init/01_schema.sql), diccionario de 15 tablas y [diagrama ER vigente](../modelo-datos/diagrama_relacional.png), contrastado con el histórico de 14 tablas | [`Modelo de Datos.md`](../../entregables/Modelo%20de%20Datos.md) y su DOCX con el diagrama vigente insertado |
| 12 | Diagramas UML | **No.** No se encontraron diagramas UML | Diagramas Mermaid en [`ARQUITECTURA.md`](../ARQUITECTURA.md) y 14 modelos BPMN en [`bpmn/v3/`](../bpmn/v3/README.md) | [`DIAGRAMAS_UML.md`](DIAGRAMAS_UML.md) |
| 13 | Requisitos no funcionales | **No.** Solo mencionados o comprometidos en Fase 1 | Hoja RNF del XLSX de requisitos (RNF-01…RNF-40) y casos CP-29…CP-39 del plan de pruebas | [`REQUISITOS_NO_FUNCIONALES.md`](REQUISITOS_NO_FUNCIONALES.md) |
| 14 | Docker | **No.** Solo mencionado o comprometido en Fase 1 | [`docker-compose.yml`](../../docker-compose.yml), Dockerfiles, [`EVIDENCIA_DOCKER.md`](../evidencia/EVIDENCIA_DOCKER.md) | [`DOCKER.md`](DOCKER.md) |
| 15 | Pruebas | **No.** Solo mencionado o comprometido en Fase 1 | Suite pytest/Vitest/Cypress, CI y matriz oficial de 97 casos; UAT/SUS sin participantes externos, diferida explícitamente a la próxima entrega | [`PRUEBAS.md`](PRUEBAS.md) y [`CIERRE_UAT_SUS.md`](../pruebas/CIERRE_UAT_SUS.md) |
| 16 | Manual técnico | **Parcial.** Guía de instalación/configuración, no manual completo | Se amplió con operación y apagado, diagnóstico/logs, respaldo manual, restauración controlada y límites operativos; no afirma recuperación probada en producción | [`Manual Tecnico.md`](../../entregables/Manual%20Tecnico.md) y DOCX actualizado |
| 17 | Innovación | **Sí, pero dentro de otro documento** | Se creó documento independiente que separa innovación propuesta, funciones implementadas y resultados no medidos | [`Innovacion.md`](../../entregables/Innovacion.md) y DOCX |

## Cierre documental del 01-12-2026

- **Guía 1.5 §§6–8:** completadas en el DOCX con evidencias, plan de trabajo y carta Gantt.
- **Retrospectiva:** consolidada en [`ACTA_RETROSPECTIVA.md`](ACTA_RETROSPECTIVA.md), a partir
  de los nueve diarios y `REC-61`.
- **UAT/SUS:** diferida a la próxima entrega; no se ejecutó con participantes externos.
  No se inventan puntajes SUS ni tiempos. `REC-18` y `REC-70` permanecen pendientes.

## Cómo leer este paquete

1. Gestión: [`PRODUCT_VISION.md`](PRODUCT_VISION.md), [`PRODUCT_BACKLOG.md`](PRODUCT_BACKLOG.md),
   [`SPRINT_BACKLOG.md`](SPRINT_BACKLOG.md).
2. Documentación técnica: [`SRS.md`](SRS.md), [`REQUISITOS_NO_FUNCIONALES.md`](REQUISITOS_NO_FUNCIONALES.md),
   [`MODELO_DE_DATOS.md`](MODELO_DE_DATOS.md), [`DIAGRAMAS_UML.md`](DIAGRAMAS_UML.md).
3. Operación y pruebas: [`DOCKER.md`](DOCKER.md), [`PRUEBAS.md`](PRUEBAS.md),
   [`MANUAL_TECNICO.md`](MANUAL_TECNICO.md).
4. Metodología: [`DEFINITION_OF_DONE.md`](DEFINITION_OF_DONE.md),
   [`RETROSPECTIVAS.md`](RETROSPECTIVAS.md), [`INNOVACION.md`](INNOVACION.md).

> Para el alcance, mira [`../DOCUMENTACION_GENERAL.md`](../DOCUMENTACION_GENERAL.md).
> Si algo difiere de un documento histórico, la diferencia está registrada en
> [`../AUDITORIA_JIRA.md`](../AUDITORIA_JIRA.md).
