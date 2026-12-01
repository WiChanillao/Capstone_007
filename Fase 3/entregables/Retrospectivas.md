# Retrospectivas — índice de evidencia versionada

Aquí se ordenan los diarios individuales, el ticket `REC-61` y la retrospectiva de la
presentación final. El acta consolidada de cierre está en
[`ACTA_RETROSPECTIVA.md`](../docs/entregables/ACTA_RETROSPECTIVA.md).

La retroalimentación indicó que no encontraba un documento de retrospectivas. La evidencia
sí existe, pero estaba repartida entre el ticket `REC-61`, los diarios individuales y la
presentación final.

## Evidencia localizada

| Evidencia | Ruta | Qué aporta |
|---|---|---|
| Acta consolidada de cierre | [`ACTA_RETROSPECTIVA.md`](../docs/entregables/ACTA_RETROSPECTIVA.md) | Síntesis de los tres ejes, citas de los diarios y acuerdos de mejora |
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
| UAT y SUS quedaron como protocolo, no como ejecución | [`PROTOCOLO_UAT_SUS.md`](../docs/pruebas/PROTOCOLO_UAT_SUS.md) y [`CIERRE_UAT_SUS.md`](../docs/pruebas/CIERRE_UAT_SUS.md) | Se cerró por alcance; `REC-18`/`REC-70` quedan como deuda de validación y ningún CSV de diagnóstico se presenta como SUS |
| El diseño inicial describía más funcionalidad de la que entró en `main` | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2 | Se reclasificaron tickets y se documentaron decisiones fuera de alcance |
| La documentación histórica tenía nombres y conteos distintos | [`AUDITORIA_JIRA.md`](../docs/AUDITORIA_JIRA.md), [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) | Se creó una fuente única de alcance y se conservó el historial |
| Puntos limpios externos y CORS de producción necesitan validación | [`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §5 | `REC-105`, `REC-155` y `REC-156` permanecen abiertos |

**Conclusión:** el acta consolidada de
[`ACTA_RETROSPECTIVA.md`](../docs/entregables/ACTA_RETROSPECTIVA.md) ordena la reflexión del
equipo y distingue lo que ya estaba registrado de lo que queda como mejora. No se atribuyen
acuerdos nuevos ni una sesión que no esté documentada.
