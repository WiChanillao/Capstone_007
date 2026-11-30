# Product Backlog — tablero Jira `REC`

**Estado:** documento de organización del backlog real. No crea tickets nuevos.

La fuente es [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv), exportación auditada del
proyecto Jira `REC` con **161 issues** (`REC-1`…`REC-161`). El inventario, el contraste
issue por issue y el resultado de los cambios aplicados están en
[`CONTRASTE_161.md`](../docs/jira/CONTRASTE_161.md), [`AUDITORIA_JIRA.md`](../docs/AUDITORIA_JIRA.md) y
[`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §7.

## Épicas del product backlog

| Épica | Nombre real en Jira | Issues | Tipo de trabajo representado |
|---|---|---:|---|
| `REC-20` | Épica: Modelo de visión y dataset | 15 | Curación, entrenamiento y evaluación del modelo |
| `REC-21` | Épica: Base de datos MySQL | 16 | Esquema, semilla, consultas y persistencia |
| `REC-22` | Épica: Backend e integración | 28 | API `/predict`, rutas `/db`, seguridad y Docker |
| `REC-23` | Épica: Frontend y experiencia de usuario | 41 | Menú, escáner, mapa, simulador y desafío |
| `REC-24` | Épica: Documentación, pruebas y entrega | 56 | Requisitos, BPMN, pruebas, Jira y presentación |
| *(sin épica)* | Issues sin `epica_padre` en la exportación | 5 | Registros históricos sin agrupar |

**Total: 161 issues.** Los estados vigentes en la exportación son `Finalizada`, `En curso`,
`Tareas por hacer` y `En revisión` (esta última sin issues al momento de la auditoría).

## Priorización y criterios

- La exportación conserva `prioridad`, `story_points`, `estado`, `resolucion`,
  `persona_asignada`, `etiquetas` y `vencimiento` por issue.
- Jira **no expone campo de criterios de aceptación**: la columna
  `tiene_criterios_aceptacion_en_jira` vale `NO`. Los criterios reales se pegaron como
  comentarios desde el plan de pruebas; ver [`CRITERIOS_ACEPTACION.md`](../docs/jira/CRITERIOS_ACEPTACION.md).
- El backlog se ajustó el 20-11-2026 sin borrar tickets: 30 cambios verificados, 0 anomalías.
  Los tickets `REC-128`/`REC-129` se reclasificaron como decisión documentada y `REC-157`
  se cerró con evidencia de PWA.
- La deuda abierta se mantiene explícita: `REC-18`, `REC-19`, `REC-20`, `REC-21`, `REC-24`,
  `REC-62`…`REC-65`, `REC-70`, `REC-93`, `REC-105`, `REC-122`, `REC-154`…`REC-156`.
  Ver [`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §5.

## Ejemplos de trazabilidad

| Clave | Épica | Por qué sirve como ejemplo |
|---|---|---|
| `REC-1` | `REC-20` | Curación y etiquetado del dataset base (3 clases) |
| `REC-61` | `REC-24` | Retrospectiva del proyecto; vinculada en [`RETROSPECTIVAS.md`](../docs/entregables/RETROSPECTIVAS.md) |
| `REC-105` | `REC-22` | CORS de producción; sigue abierta porque no hay dominio real |
| `REC-140` | `REC-23` | Impacto automático desde MySQL; sustituye sliders y escenarios manuales |
| `REC-157` | `REC-23` | PWA cerrada con evidencia `vite.config.js` + `sw.test.js` |

> El inventario completo, con resumen, estado y sprint por clave, está en
> [`INVENTARIO_REC.csv`](../docs/jira/INVENTARIO_REC.csv). Este documento solo lo ordena para
> que el backlog pueda revisarse sin abrir Jira.
