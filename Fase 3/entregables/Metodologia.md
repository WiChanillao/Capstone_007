# Metodología declarada y justificada

**Estado:** documento de consolidación. No sustituye al entregable original de Fase 1.

## 1. Metodología declarada

La Guía 1.5 declara **Scrum** en la sección 5:
[`Fase 1/1.5_GuiaEstudiante_Fase 1_Definicion Proyecto APT.docx`](../../Fase%201/1.5_GuiaEstudiante_Fase%201_Definicion%20Proyecto%20APT.docx).
La Fase 2 además asocia el ciclo **CRISP-DM** para el trabajo de datos y modelo:
[`Fase 2/2.6_GuiaEstudiante_Fase 2_Informe Final Proyecto APT.docx`](../../Fase%202/2.6_GuiaEstudiante_Fase%202_Informe%20Final%20Proyecto%20APT.docx) §3.

| Práctica | Cómo se declaró | Evidencia real en `main` |
|---|---|---|
| Sprints | Ciclos cortos de trabajo por entrega | [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv): etiquetas `Sprint 1`…`Sprint 4 - histórico` |
| Tablero y roles | Historias asignadas, estados y prioridad | [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv): columnas `estado`, `persona_asignada`, `prioridad`, `story_points` |
| Entregables por iteración | Evidencia al cierre de cada fase | Carpetas `Fase 1/`, `Fase 2/`, `Fase 3/` y [presentación final](../README.md) |
| Datos y modelo | CRISP-DM: entendimiento, preparación, modelado, evaluación y despliegue | [`CrispDM_Ecolearn.ipynb`](../docs/crisp-dm/CrispDM_Ecolearn.ipynb) y [resultados documentados](../README.md#crisp-dm) |
| Retrospección | Registro de problemas y soluciones | `REC-61` en [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv) y [índice de retrospectivas](../docs/entregables/RETROSPECTIVAS.md) |

## 2. Justificación con restricciones reales

Scrum se justifica porque el problema tiene **incertidumbre de modelo y de interfaz** a la vez:
el dataset necesitó limpieza y balanceo, el modelo se evaluó por iteraciones y la PWA se
ajustó después de probar el flujo foto → detección → escaneo → impacto. El tablero `REC`
conserva 161 tickets y 5 épicas (`REC-20`…`REC-24`), con estados `Tareas por hacer`,
`En curso`, `En revisión` y `Finalizada`. CRISP-DM se justifica porque el resultado final
depende de un pipeline de datos reproducible, no solo de código de aplicación.

La [diapositiva 9](https://github.com/WiChanillao/Capstone_007/blob/main/Fase%203/docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx)
describe la adopción como **"Scrumban aplicado parcialmente"**: se usaron sprints y tablero,
pero no hay evidencia de control de WIP, reglas formales para tomar trabajo ni medición de
tiempo de ciclo. Ese límite también está registrado en
[`REVISION_PAUTA_APT.md`](../docs/REVISION_PAUTA_APT.md) y no se presenta como práctica cumplida.

## 3. Desviaciones documentadas

- La Guía 2.6 §3 menciona **5 sprints** y PostgreSQL; el tablero real tiene sprints 1–4 y la
  implementación final usa **MySQL 8**. El conteo vigente es el del tablero y el esquema.
- El documento inicial hablaba de dashboard B2B y Macro-F1; el alcance entregado es una PWA
  anónima con `mAP@50 = 0,562` en validación. Ver
  [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §§2 y 4.
- Las épicas y la deuda abierta se ajustaron el 20-11-2026; el resultado verificado está en
  [`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §7 y
  [`AUDITORIA_JIRA.md`](../docs/AUDITORIA_JIRA.md).

**Conclusión:** la metodología está declarada, justificada con evidencia verificable y con
sus límites explicitados. No se afirma un nivel de madurez Scrum mayor al que muestran los
artefactos.
