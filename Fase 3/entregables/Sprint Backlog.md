# Sprint Backlog — sprints históricos del tablero `REC`

**Estado:** documento de organización. Las etiquetas y cantidades salen de la columna
`sprint` de [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv); no se inventan fechas.

La [diapositiva 9](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx)
resume el trabajo como "Sprints 1–4, backlog y tablero con estados de trabajo". La
exportación conserva dos convenciones de nombre que conviven (`Sprint 1` y
`Sprint 1 - histórico`); se listan tal cual para no reescribir el historial.

| Etiqueta en Jira | Issues | Uso |
|---|---:|---|
| `Sprint 1 - histórico` | 5 | Primeras historias de dataset, inferencia, esquema, prototipo y Docker |
| `Sprint 1` | 28 | Segundo registro de Sprint 1 en la exportación |
| `Sprint 2 - histórico` | 13 | Avance de backend/base de datos y frontend |
| `Sprint 2` | 2 | Registros adicionales del Sprint 2 |
| `Sprint 3 - histórico` | 12 | Integración, módulos de interfaz y pruebas |
| `Sprint 4 - histórico` | 31 | Cierre, documentación, retrospectiva y entrega |
| *(sin etiqueta de sprint)* | 70 | Issues del tablero que no fueron asignados a un sprint en la exportación |

**Total: 161 issues.**

## Ejemplo verificable del Sprint 1 histórico

| Clave | Resumen | SP | Estado actual |
|---|---|---:|---|
| `REC-1` | Curación y etiquetado del dataset base en Roboflow (3 clases) | 5 | Finalizada |
| `REC-2` | Entrenamiento YOLO11n - iteración 1 (dataset sin limpiar) | 5 | Finalizada |
| `REC-3` | Endpoint REST de inferencia en FastAPI (`/predict`) | 5 | Finalizada |
| `REC-4` | Catálogo semántico y esquema relacional de residuos (14 tablas) | 3 | Finalizada |
| `REC-5` | Prototipo de interfaz web y arquitectura de componentes | 3 | Finalizada |

> `REC-4` dice 14 tablas porque era el diseño inicial; el esquema real de
> [`01_schema.sql`](../docker/mysql/init/01_schema.sql) tiene **15**. La diferencia está
> documentada en [`MODELO_DE_DATOS.md`](../docs/entregables/MODELO_DE_DATOS.md) y no se oculta.

## Cierre de sprint

El cierre de cada historia se rige por la
[Definition of Done](../docs/entregables/DEFINITION_OF_DONE.md) vigente. La retrospectiva del Sprint 4 quedó
registrada como `REC-61` y se organiza en [`RETROSPECTIVAS.md`](../docs/entregables/RETROSPECTIVAS.md).

No hay evidencia versionada de control de WIP, tiempo de ciclo ni reglas formales de
"pull"; por eso la presentación final habla de **Scrumban parcial** y no de Scrum completo.
Ver [`METODOLOGIA.md`](../docs/entregables/METODOLOGIA.md) y
[`REVISION_PAUTA_APT.md`](../docs/REVISION_PAUTA_APT.md).
