# Product Vision — EcoScan / EcoLearn

**Estado:** consolidación de la visión ya documentada en Fase 1 y en la presentación final.
No se agrega funcionalidad nueva.

## Visión

> Sistema web inteligente de clasificación de residuos en puntos limpios mediante visión
> computacional, que reduzca la contaminación cruzada en el origen y facilite el
> cumplimiento de la Ley REP.

Fuente literal: diapositiva 1 de
[`EcoScan_Proyecto_Capstone_Ampliado.pptx`](../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx).
La visión se desarrolla en las diapositivas 5, 6, 15 y 18 y en las secciones 2–4 de
[`1.5_GuiaEstudiante_Fase 1_Definicion Proyecto APT.docx`](../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx).

## Problema y usuario

| Elemento | Contenido documentado | Evidencia |
|---|---|---|
| Problema | Menos del 10 % de reciclaje efectivo y hasta 28 % de contaminación cruzada en puntos limpios de retail | Diapositivas 2–3 del PPT de Fase 1 |
| Usuario | Visitante anónimo que llega con una foto y necesita saber dónde descartar | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §1 |
| Objetivo general | Clasificar residuos desde una foto y entregar instrucciones de reciclaje | Diapositiva 5 del PPT de Fase 1 |
| Propuesta de valor | Certeza al momento de reciclar, aprendizaje in situ y trazabilidad de inferencias | Diapositiva 6 del PPT de Fase 1 |
| KPIs propuestos | < 2 s por inferencia, ≥ 90 % de pureza, −28 % de contaminación cruzada, 100 % de trazabilidad RETC | Diapositiva 15 del PPT de Fase 1 |

## Visión frente a lo entregado

La tabla distingue **propuesta inicial** de **estado real verificado**. No se reclama el
cumplimiento de KPIs que no fueron medidos en un piloto.

| Propuesta de Fase 1 | Estado real en `main` | Evidencia |
|---|---|---|
| PWA de acceso inmediato | Implementada: React 19 + Vite + Tailwind, sesión anónima en `localStorage` | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §4 |
| Modelo multiclase con Macro-F1 | YOLO11n con 3 clases; métrica oficial reportada es `mAP@50 = 0,562` en validación | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §1 y §2.2 |
| Dashboard B2B y reportería RETC | **No entregado**; queda como propuesta/deuda | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2 |
| Despliegue escalable y alta disponibilidad | **No entregado**; hay Docker Compose local y un túnel temporal documentado | [`ENTREGA.md`](../docs/ENTREGA.md) §2 |
| Trazabilidad 100 % para RETC | Parcial: inferencias y escaneos se persisten en MySQL; no hay reporte RETC | [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) |
| Piloto de 4 semanas y pureza ≥ 90 % | **No ejecutado**; UAT/SUS sigue pendiente | [`PROTOCOLO_UAT_SUS.md`](../docs/pruebas/PROTOCOLO_UAT_SUS.md) |

## Alcance MVP

La retroalimentación observó que el documento de inicio no identificaba el alcance MVP. Se
explicita aquí, sin reescribir el DOCX histórico:

> **MVP entregado:** una PWA anónima donde el visitante sube una foto, recibe material,
> confianza e instrucciones, el análisis se persiste en MySQL y el impacto se calcula desde
> esos escaneos. Se complementa con mapa de puntos limpios y desafío verde.

| Incluido en el MVP | Fuente |
|---|---|
| Foto → YOLO11n (3 clases) → instrucciones | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §§1 y 5 |
| Persistencia de sesión, escaneos e inferencia | [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) |
| Impacto de 30 días y avance del desafío desde MySQL | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §6 |
| Mapa Leaflet con 35 puntos y filtros | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §4 |
| Docker Compose con 3 servicios `healthy` | [`DOCKER.md`](../docs/entregables/DOCKER.md) |

| Explícitamente fuera del MVP | Fuente |
|---|---|
| Login, roles, cuentas y panel administrativo | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2 |
| Dashboard B2B, reportería RETC y piloto en retail | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2 |
| Umbrales por clase, PostGIS, Redis y despliegue automático | [`DECISIONES.md`](../docs/DECISIONES.md) |

## Documento citado por el docente

La retroalimentación nombra `Informe de visión.docx`. En el repositorio existe
[`Informe de pruebas EcoLearn base de datos, API y modelo de visión.docx`](../../Fase%202/Evidencia/Informe%20de%20pruebas%20EcoLearn%20base%20de%20datos,%20API%20y%20modelo%20de%20visi%C3%B3n.docx),
que es un informe de pruebas de **visión por computador**, no un documento de Product Vision.
Para evitar esa confusión, esta página consolidó la visión de producto desde el PPT y la
guía de definición, citando las diapositivas exactas.
