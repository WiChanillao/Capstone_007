# Requisitos no funcionales — RNF-01…RNF-40

**Estado:** índice de la evidencia RNF ya existente. La retroalimentación decía que solo
estaban "mencionados o comprometidos en Fase 1"; la fuente vigente es el XLSX de Fase 3.

## Fuente

[`EcoScan_Requisitos_Funcionales.xlsx`](../docs/requisitos/EcoScan_Requisitos_Funcionales.xlsx),
hoja **Requisitos no funcionales**: 40 requisitos `RNF-01`…`RNF-40`, con estado reconciliado
el 20-11-2026. Los casos de prueba asociados son `CP-29`…`CP-39` en
[`PLAN_DE_PRUEBAS_EcoLearn.md`](../docs/pruebas/PLAN_DE_PRUEBAS_EcoLearn.md) §187–198.

## Categorías y evidencia

| Categoría | Qué cubre | Evidencia verificable |
|---|---|---|
| Rendimiento | Latencia de inferencia y respuesta de API; límite de 30 req/IP/min en `/predict` | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §§1 y 5, [`main.py`](../ecoscan-backend/main.py) |
| Seguridad | CORS por entorno sin comodín, CSP, consultas parametrizadas y escape HTML del mapa | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §8, [`CRITERIOS_ACEPTACION.md`](../docs/jira/CRITERIOS_ACEPTACION.md) CP-36 |
| Disponibilidad y salud | `/health` con MySQL disponible → `200`; sin MySQL → `degraded` | [`health.txt`](../docs/evidencia/health.txt), CP-01 y CP-02 |
| Privacidad | Sesión anónima; sin login, cuentas ni consentimiento implementado | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §§1 y 2.2 |
| Usabilidad y accesibilidad | Interfaz en español, mobile-first y sin códigos internos visibles | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §4 |
| Desplegabilidad | Docker Compose con 3 servicios `healthy`, healthchecks y contenedores no root | [`EVIDENCIA_DOCKER.md`](../docs/evidencia/EVIDENCIA_DOCKER.md), [`docker-compose-ps.txt`](../docs/evidencia/docker-compose-ps.txt) |
| Mantenibilidad | CI, cobertura, `pip-audit`, `npm audit` y trazabilidad Jira | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml), [`PRUEBAS.md`](../docs/entregables/PRUEBAS.md) |

## Deuda declarada

| RNF / ticket | Situación real |
|---|---|
| RNF-36 | Cobertura no reportada en algunas ejecuciones históricas; la cifra vigente documentada es 74 % en el backend |
| RNF-07 / `REC-105` | CORS de producción pendiente: no hay dominio real definido, por eso no se usa `*` |
| RNF-27 / RNF-28 / `REC-18`, `REC-70` | No hay entorno productivo ni UAT/SUS ejecutada; solo hay protocolo y túnel temporal |
| `REC-63` | Meta `mAP@50 ≥ 0,65` no alcanzada (`0,562` en validación) |

La deuda completa está en [`BACKLOG_PROPUESTO.md`](../docs/jira/BACKLOG_PROPUESTO.md) §5 y
[`DECISIONES.md`](../docs/DECISIONES.md). No se presenta como requisito cumplido.
