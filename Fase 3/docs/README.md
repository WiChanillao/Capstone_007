# Documentación del proyecto — EcoLearn Chile / EcoScan

Documentación vigente y entregables de las fases 1, 2 y 3, incorporados al
repositorio para que todo quede disponible desde un solo clone. Esta carpeta
ordena la documentación del proyecto; la guía de ejecución está en
[`../README.md`](../README.md).

## Documentación vigente (20-11-2026)

| Archivo | Contenido |
|---|---|
| [`RESUMEN_AUDITORIA_2026-11-20.md`](RESUMEN_AUDITORIA_2026-11-20.md) | Resumen ordenado de lo revisado, creado y corregido. |
| [`DOCUMENTACION_GENERAL.md`](DOCUMENTACION_GENERAL.md) | Alcance real, nombres de módulos, flujos, API, datos y deuda conocida. |
| [`ARQUITECTURA.md`](ARQUITECTURA.md) | Diagrama Mermaid actualizado y revisado contra el código, flujo de inferencia y brechas del diagrama histórico. |
| [`AUDITORIA_JIRA.md`](AUDITORIA_JIRA.md) | Contraste del tablero REC (161 issues) contra `main @ af7d14d`. |
| [`jira/`](jira/) | Contraste issue por issue, inventario, mapa de claves y backlog aplicado en Jira el 20-11-2026 (30 cambios). |
| [`DECISIONES.md`](DECISIONES.md), [`ENTREGA.md`](ENTREGA.md) | Decisiones técnicas y guía de entrega; complementan la documentación general. |
| [`entregables/`](entregables/) | Respuesta a la retroalimentación: visión, backlogs, DoD, retrospectivas, SRS, UML, RNF, Docker, pruebas, manual técnico, modelo de datos e innovación. |
| [`../entregables/`](../entregables/) | **Nombres literales de los 17 ítems** en `.md`/`.docx` para verificación por batch, con `verificar_entregables.bat`. |

| Carpeta | Contenido |
|---|---|
| `crisp-dm/` | `capstone_CRISDM_limpio.ipynb` (notebook de referencia) y `CrispDM_Ecolearn.ipynb` (versión final con validación/test y métricas por clase). La credencial de Roboflow **no** está incrustada: se lee desde Secrets de Colab / variable de entorno `ROBOFLOW_API_KEY`. |
| `requisitos/` | `EcoScan_Requisitos_Funcionales.xlsx` — **fuente única vigente** de los 100 requisitos (RF-01..RF-60, RNF-01..RNF-40), con estados reconciliados el 20-11-2026 contra `main @ af7d14d`. La copia de `Fase 2/Evidencia/` se consolidó aquí. |
| `bpmn/` | [`v3/`](bpmn/v3/README.md) — **paquete vigente**: 14 modelos BPMN 2.0 independientes, 14 diagramas PNG, ZIP fuente y mapeo `REC-72`…`REC-85` (Bizagi Modeler 4.3.0008). `EcoScan_Procesos_BPMN_v4_extendidos.bpmn` se conserva como referencia histórica. |
| `modelo-datos/` | `diagrama_relacional.png` es el diagrama ER vigente de las **15 tablas** del esquema; `diagrama_relacional_historico_14_tablas.png` y el DOCX de Fase 2 conservan el diseño histórico. El diccionario actualizado está en [`entregables/Modelo de Datos.md`](../entregables/Modelo%20de%20Datos.md) y su DOCX. |
| `pruebas/` | [`MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx`](pruebas/MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx) (**matriz oficial vigente**: 97 casos —6 de Infraestructura Docker—, 4 hojas —`Resumen_QA`, `Casos_de_Prueba`, `Metricas_IA_y_Evidencias`, `Trazabilidad_Jira_161`—, 161 tickets y 3 gráficos) y `PLAN_DE_PRUEBAS_EcoLearn.md` (detalle técnico). `PLAN_DE_PRUEBAS_EcoLearn.xlsx` (v1.3, 40 casos) se conserva como **fuente histórica de criterios de aceptación**; `PLAN_DE_PRUEBAS_EcoLearn_CON_EVIDENCIA.pdf` (41 páginas) e `Informe_de_pruebas_EcoScan.docx` son instantáneas históricas: no redefinen el alcance actual. El DOCX duplicado que tenía el mismo contenido que `PLAN_DE_PRUEBAS_EcoLearn.docx` se retiró el 03-12-2026; la versión PDF histórica se conserva en `pruebas/historial/`. |
| `bd/` | Scripts SQL originales consolidados en [`../../Fase 2/Evidencia/BASE DE DATOS/`](../../Fase%202/Evidencia/BASE%20DE%20DATOS/); el stack Docker usa además `docker/mysql/init/`. |
| [`evidencia/`](evidencia/) | Ejecuciones y capturas. [`evidencia/capturas/`](evidencia/capturas/) reúne las imágenes que antes estaban sueltas en la raíz de `Fase 3/`; [`pruebas/evidencia_visual/`](pruebas/evidencia_visual/) contiene las capturas citadas por el plan de pruebas. |
| [`AUDITORIA_CUMPLIMIENTO_DEFENSA.md`](AUDITORIA_CUMPLIMIENTO_DEFENSA.md) | Contraste de la pauta APT, el PPT/PDF de 41 diapositivas y la evidencia del proyecto; separa lo entregado de lo individual u operativo pendiente. |

## Diagrama de estructura y Docker

`ESTRUCTURA_PROYECTO_DOCKER.png` es una **captura real de Docker Desktop** (no
un diagrama diseñado), tomada de la ventana del proyecto `capstone`. Muestra
los tres contenedores en ejecución con sus puertos (`mysql 3307:3306`,
`backend 8000:8000`, `frontend 127.0.0.1:5173:8080`), el estado del motor y los logs de
`/health` y `/v1/models` respondiendo `200 OK`. El texto de la captura se
verificó por OCR, no por inspección visual.

## Nota de seguridad

Los notebooks incorporados fueron revisados: no contienen la API key de
Roboflow filtrada en copias antiguas. Si necesitas volver a entrenar, crea la
variable `ROBOFLOW_API_KEY` en tu entorno o en los Secretos de Colab.

## Revisión de la entrega

- [Trazabilidad de los 30 indicadores de la pauta APT](REVISION_PAUTA_APT.md).
- [Trazabilidad integral de datos, requisitos, Jira, BPMN y evidencia](TRAZABILIDAD_DATOS.md).
- [Checklist de retroalimentación docente y evidencia por ítem](entregables/README.md).
- [Diagrama actualizado con el estilo visual de Fase 2](Arquitectura_EcoLearn_actualizada.png).
- [Cierre técnico y matriz de riesgo](CIERRE_TECNICO.md).
- [Protocolo UAT/SUS diferido a la próxima entrega](pruebas/CIERRE_UAT_SUS.md): no hay participantes externos ni resultados; se conserva evidencia funcional sustituta.
