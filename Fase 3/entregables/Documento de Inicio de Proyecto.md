# Documento de Inicio de Proyecto — EcoLearn / EcoScan

El documento original de Fase 1 está en
[`Fase 1/1.5_GuiaEstudiante_Fase 1_Definicion Proyecto APT.docx`](../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx)
La retroalimentación observó que faltaba explicitar el **alcance MVP** en esa guía. Se agregó
una sección de aclaración en la guía revisada y se detalla además en el apartado 6 de este
documento. Las secciones 6–8 de la guía registran evidencias, plan de trabajo y carta Gantt.

## Elementos identificados en el documento original

| # | Elemento | Evidencia |
|---:|---|---|
| 1 | Problema | Diapositivas 2–3 de [`EcoScan_Proyecto_Capstone_Ampliado.pptx`](../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx) |
| 2 | Usuario | Guía 1.5 §§2–4 y [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §1 |
| 3 | Objetivo general | Diapositiva 5 del PPT de Fase 1 |
| 4 | Propuesta de valor | Diapositiva 6 del PPT de Fase 1 |
| 5 | KPIs propuestos | Diapositiva 15 del PPT de Fase 1: < 2 s por inferencia, ≥ 90 % de pureza, −28 % de contaminación cruzada, 100 % de trazabilidad RETC |

> Los KPIs son metas declaradas en Fase 1, no resultados medidos en terreno.

## 6. Alcance MVP

> **MVP entregado:** una PWA anónima donde el visitante sube una foto, recibe material,
> confianza e instrucciones, el análisis se persiste en MySQL y el impacto se calcula desde
> esos escaneos. Se complementa con mapa de puntos limpios y desafío verde.

| Incluido en el MVP | Fuente |
|---|---|
| Foto → YOLO11n (3 clases: Aluminio, Cartón, Plástico) → instrucciones | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §§1 y 5 |
| Persistencia de sesión, escaneos e inferencia | [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) |
| Impacto de 30 días y avance del desafío desde MySQL | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §6 |
| Mapa Leaflet con 35 puntos y filtros | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §4 |
| Docker Compose con 3 servicios `healthy` | [`DOCKER.md`](../docs/entregables/DOCKER.md) |

| Explícitamente fuera del MVP | Fuente |
|---|---|
| Login, roles, cuentas y panel administrativo | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2 |
| Dashboard B2B, reportería RETC y piloto en retail | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2 |
| Umbrales por clase, PostGIS, Redis y despliegue automático | [`DECISIONES.md`](../docs/DECISIONES.md) |

## Relación con la retroalimentación

El detalle ítem por ítem está en
[`Fase 3/docs/entregables/README.md`](../docs/entregables/README.md) y el alcance MVP
también quedó registrado en
[`PRODUCT_VISION.md`](../docs/entregables/PRODUCT_VISION.md#alcance-mvp).
