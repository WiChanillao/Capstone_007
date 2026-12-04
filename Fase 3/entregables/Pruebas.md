# Pruebas — inventario y evidencia

Aquí se juntan la matriz oficial, las suites y la evidencia de ejecución.

## Suites ejecutables

Desde `Fase 3/`:

```bash
# Backend: pytest + cobertura
cd ecoscan-backend && venv\Scripts\python.exe -m pytest -q

# Frontend: Vitest
cd ../ecoscan-frontend && npm run test:unit

# Extremo a extremo: Cypress
npm run test:e2e
```

| Suite | Archivos | Evidencia |
|---|---|---|
| Backend | [`test_main.py`](../ecoscan-backend/tests/test_main.py), [`test_rutas_db.py`](../ecoscan-backend/tests/test_rutas_db.py) | [`pytest.txt`](../docs/evidencia/pytest.txt) |
| Frontend | [`App.test.jsx`](../ecoscan-frontend/src/App.test.jsx), [`sw.test.js`](../ecoscan-frontend/src/sw.test.js), [`trivia.test.js`](../ecoscan-frontend/src/trivia.test.js) | CI de GitHub Actions |
| E2E | [`app.cy.js`](../ecoscan-frontend/cypress/e2e/app.cy.js) | 4/4 checks del PR documentados en la presentación final |
| CI | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) | pytest + cobertura + `pip-audit`; build + `test:unit` + `npm audit` |

## Matriz y plan

- [`MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx`](../docs/pruebas/MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx):
  **97 casos**, 6 de Docker, 4 hojas (`Resumen_QA`, `Casos_de_Prueba`,
  `Metricas_IA_y_Evidencias`, `Trazabilidad_Jira_161`), 161 tickets y 3 gráficos.
- [`PLAN_DE_PRUEBAS_EcoLearn.md`](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.md): detalle técnico
  y equivalencia `CP-01`…`CP-40` con el XLSX histórico.
- [`PLAN_DE_PRUEBAS_EcoLearn.xlsx`](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.xlsx): v1.3,
  40 casos, fuente de los criterios de aceptación copiados a Jira.
- [`CRITERIOS_ACEPTACION.md`](../docs/jira/CRITERIOS_ACEPTACION.md): 17 tickets con AC y 0 anomalías.

## Conteos documentados

La documentación registra dos cifras de backend por corresponder a iteraciones distintas:
la presentación final muestra **42 pruebas** y la documentación posterior reporta **36 con
cobertura 74 %**. Se conservan ambas como evidencia histórica; no se usa la mayor para
afirmar cobertura actual. Frontend: **24 pruebas**. Cypress: **4/4**.

## Cierre por alcance

[`PROTOCOLO_UAT_SUS.md`](../docs/pruebas/PROTOCOLO_UAT_SUS.md) está listo, pero **UAT/SUS no se
ejecutó como sesión formal con participantes externos**. El CSV de `n=14` corresponde a la encuesta
inicial de hábitos y preferencias. UAT/SUS queda diferida a la próxima entrega en
[`CIERRE_UAT_SUS.md`](../docs/pruebas/CIERRE_UAT_SUS.md): no hay puntaje SUS ni resultados de
usuarios externos, y `REC-18`/`REC-70` quedan como deuda de validación.
Ver [`CRITERIOS_ACEPTACION.md`](../docs/jira/CRITERIOS_ACEPTACION.md) CP-40 y
[`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §10.

La métrica oficial del modelo es `mAP@50 = 0,562` en validación (61 imágenes / 109
instancias); la meta `≥ 0,65` sigue pendiente en `REC-63`.
