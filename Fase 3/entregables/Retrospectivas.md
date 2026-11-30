# Retrospectivas — índice de evidencia versionada

**Estado:** índice y síntesis verificable. No se inventa un acta de equipo que no existe en
el repositorio.

La retroalimentación indicó que no encontraba un documento de retrospectivas. La evidencia
sí existe, pero estaba repartida entre el ticket `REC-61`, los diarios individuales y la
presentación final.

## Evidencia localizada

| Evidencia | Ruta | Qué aporta |
|---|---|---|
| `REC-61` — "Retrospectiva del proyecto: problemas y soluciones" | [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv) (clave `REC-61`, Sprint 4 - histórico, `Finalizada`) | Registro en el tablero |
| Diarios individuales Fase 1 (3) | [`Fase 1/`](../../Fase%201/) — archivos `*_1.2_APT122_DiarioReflexionFase1.docx` | Reflexión personal de cada integrante |
| Diarios individuales Fase 2 (3) | [`Fase 2/`](../../Fase%202/) — archivos `*_2.1_APT122_DiarioReflexionFase2.docx` | Reflexión personal de cada integrante |
| Diarios individuales Fase 3 (3) | [`Fase 3/docs/`](../docs/) — archivos `*_3.1_APT122_DiarioReflexionFase3.docx` | Reflexión personal de cada integrante |
| Presentación final, diapositiva 9 | [`EcoLearn_Presentacion_Final_Fase3.pptx`](../docs/presentacion/EcoLearn_Presentacion_Final_Fase3.pptx) | "Scrumban aplicado parcialmente" y límites de evidencia |
| Presentación final, diapositiva 10 | Mismo PPT | "Qué queda por acreditar" |
| Revisión de pauta | [`REVISION_PAUTA_APT.md`](../docs/REVISION_PAUTA_APT.md) | Pendientes por indicador |

## Síntesis de retrospectiva verificable

| Aprendizaje | Evidencia | Acción real tomada |
|---|---|---|
| La adopción de Scrum fue parcial: faltan WIP, tiempo de ciclo y reglas de "pull" | Diapositiva 9 del PPT final; `REVISION_PAUTA_APT.md` | Se reporta como **Scrumban parcial**, no como Scrum completo |
| El modelo no alcanzó la meta `≥ 0,65` | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §1 | Se mantiene `mAP@50 = 0,562` como cifra oficial y `REC-63` abierto |
| UAT y SUS quedaron como protocolo, no como ejecución | [`PROTOCOLO_UAT_SUS.md`](../docs/pruebas/PROTOCOLO_UAT_SUS.md); diapositiva 10 | `REC-18`/`REC-70` siguen abiertos; ningún CSV de diagnóstico se presenta como SUS |
| El diseño inicial describía más funcionalidad de la que entró en `main` | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2 | Se reclasificaron tickets y se documentaron decisiones fuera de alcance |
| La documentación histórica tenía nombres y conteos distintos | [`AUDITORIA_JIRA.md`](../docs/AUDITORIA_JIRA.md), [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) | Se creó una fuente única de alcance y se conservó el historial |
| Puntos limpios externos y CORS de producción necesitan validación | [`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §5 | `REC-105`, `REC-155` y `REC-156` permanecen abiertos |

**Conclusión:** hay evidencia de retrospectiva individual y de cierre, pero no un acta
formal de equipo versionada. Esta página organiza lo que existe y evita atribuir acuerdos
que no están registrados.
