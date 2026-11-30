# SRS / Especificación de requisitos — EcoLearn / EcoScan

**Estado:** índice de la especificación vigente. La retroalimentación marcó "N/A" para SRS
porque la metodología declarada es Scrum; se conserva este documento para que el revisor
encuentre dónde están los requisitos sin abrir el Excel.

## Fuente única

[`EcoScan_Requisitos_Funcionales.xlsx`](../docs/requisitos/EcoScan_Requisitos_Funcionales.xlsx)
es la fuente vigente. Hoja `Resumen`: **100 requisitos**, reconciliados el 20-11-2026 contra
el código en `main`.

| Bloque | Identificadores | Cantidad | Contenido |
|---|---|---:|---|
| Requisitos funcionales | `RF-01`…`RF-60` | 60 | Escáner IA, puntos limpios, simulador, desafío, persistencia y API |
| Requisitos no funcionales | `RNF-01`…`RNF-40` | 40 | Rendimiento, seguridad, disponibilidad, privacidad, usabilidad y despliegue |

Ver detalle de RNF en [`REQUISITOS_NO_FUNCIONALES.md`](../docs/entregables/REQUISITOS_NO_FUNCIONALES.md).

## Estructura de la especificación

| Sección del sistema | Requisitos representativos | Tickets relacionados |
|---|---|---|
| Modelo y dataset | Clasificación de 3 clases, evaluación con validación y test | `REC-20`, `REC-63` |
| Backend e integración | `POST /predict`, `/health`, `/v1/models`, rutas `/db`, CORS | `REC-22`, `REC-105`, `REC-142` |
| Base de datos | Esquema `ecoscan`, persistencia de escaneos e inferencias | `REC-21`, `REC-140` |
| Frontend | Menú + 4 módulos, PWA, mapa Leaflet, trivia | `REC-23`, `REC-137`, `REC-157` |
| Documentación y entrega | BPMN, matriz de pruebas, presentación y auditoría Jira | `REC-24`, `REC-72`…`REC-85` |

La correspondencia requisito → ticket → caso de prueba → evidencia está en
[`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) y en la hoja
`Trazabilidad_Jira_161` de
[`MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx`](../docs/pruebas/MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx).

## Cambios de línea base que la especificación refleja

Algunos RF del diseño inicial ya no describen el sistema entregado. La tabla siguiente evita
leerlos como funcionalidad vigente:

| Requisitos históricos | Situación real | Ticket |
|---|---|---|
| RF-15…RF-17, RF-44 (sliders e impacto anual) | Sustituidos por impacto automático de últimos 30 días desde `ecoscan.escaneos` | `REC-140` |
| RF-45, RF-47…RF-49 (guardar/comparar escenarios) | Retirados por decisión de diseño | `REC-140` |
| RF-19…RF-22 (progreso e insignia manual) | Sustituidos por avance derivado de escaneos en MySQL | `REC-137`, `REC-160` |
| RNF-03 (`GET /health`) | Implementado; sin MySQL responde `degraded` | `REC-142` |

Detalle en [`CRITERIOS_ACEPTACION.md`](../docs/jira/CRITERIOS_ACEPTACION.md) §3.

## Documentos relacionados

- Guía de definición: [`Fase 1/1.5_GuiaEstudiante_Fase 1_Definicion Proyecto APT.docx`](../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx)
- Informe de Fase 2: [`Fase 2/2.6_GuiaEstudiante_Fase 2_Informe Final Proyecto APT.docx`](../../Fase%202/2.6_GuiaEstudiante_Fase%202_Informe%20Final%20Proyecto%20APT.docx) §5
- Plan de pruebas: [`PLAN_DE_PRUEBAS_EcoLearn.md`](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.md)
- Matriz oficial: 97 casos (6 de Docker) + 161 tickets
