# Definition of Done (DoD) — EcoLearn / EcoScan

**Estado:** formalización vigente construida a partir de prácticas ya verificadas.  
**Importante:** no se encontró un documento histórico llamado "Definition of Done" en el
repositorio. Por eso esta página no afirma que existió antes; organiza los criterios que
realmente se aplicaron y los hace revisables.

## Criterios de terminado

Una historia o ticket se marca `Finalizada` solo cuando se cumplen los puntos aplicables:

| # | Criterio | Evidencia real |
|---:|---|---|
| 1 | El trabajo coincide con un requisito o decisión documentada, no con funcionalidad improvisada | [`EcoScan_Requisitos_Funcionales.xlsx`](../docs/requisitos/EcoScan_Requisitos_Funcionales.xlsx), [`DECISIONES.md`](../docs/DECISIONES.md) |
| 2 | Los criterios de aceptación se toman del plan de pruebas; no se redactan criterios nuevos dentro de Jira | [`CRITERIOS_ACEPTACION.md`](../docs/jira/CRITERIOS_ACEPTACION.md), [`PLAN_DE_PRUEBAS_EcoLearn.md`](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.md) |
| 3 | El código o el cambio documentado está en `main` y pasa la CI | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml), [`README.md` de Fase 3](../README.md) §Pruebas |
| 4 | Existe evidencia versionada: prueba, salida, captura o documento con ruta citada | [`evidencia/`](../docs/evidencia/), [`MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx`](../docs/pruebas/MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx) |
| 5 | Si el cambio afecta infraestructura, los servicios quedan `healthy` | [`EVIDENCIA_DOCKER.md`](../docs/evidencia/EVIDENCIA_DOCKER.md), [`docker-compose-ps.txt`](../docs/evidencia/docker-compose-ps.txt) |
| 6 | La documentación vigente se actualiza y las contradicciones quedan registradas | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md), [`AUDITORIA_JIRA.md`](../docs/AUDITORIA_JIRA.md) |
| 7 | La deuda que no se resuelve se mantiene abierta o se explicita como fuera de alcance | [`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §§1 y 5 |
| 8 | No se versionan secretos, `.env` reales ni dependencias | [`.gitignore`](../../.gitignore) |

## Aplicación en el tablero

- Los AC de 40 casos se copiaron como comentarios en 17 tickets abiertos; Jira no tiene un
  campo propio para ellos. Detalle en [`CRITERIOS_ACEPTACION.md`](../docs/jira/CRITERIOS_ACEPTACION.md) §4.
- `REC-128` y `REC-129` no se cerraron como funcionalidad: se reclasificaron como
  "decisión documentada" porque no existen escenarios guardados ni comparación de escenarios.
- `REC-157` sí se cerró con evidencia de PWA (`vite.config.js` + `sw.test.js`).
- Siguen abiertos, entre otros, `REC-18`/`REC-70` (UAT/SUS sin ejecutar), `REC-63`
  (`mAP@50 = 0,562 < 0,65`), `REC-105` (dominio de producción para CORS) y
  `REC-155`/`REC-156` (25 puntos externos sin validar).

**Límite:** la DoD no convierte una decisión documentada en funcionalidad entregada ni
permite marcar como terminado un trabajo sin evidencia rastreable.
