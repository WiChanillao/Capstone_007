# Innovación — EcoLearn / EcoScan

**Estado:** documento propio de innovación. La retroalimentación indicaba que el tema solo
aparecía dentro del diario de Fase 1 y del PPT; aquí se organiza con evidencia verificable.

## 1. Innovación declarada en Fase 1

| Elemento | Contenido | Evidencia |
|---|---|---|
| Modelo de valor | Certeza al reciclar, aprendizaje in situ y reducción de confusión frente a símbolos plásticos | Diapositiva 6 de [`EcoScan_Proyecto_Capstone_Ampliado.pptx`](../../Fase%201/EcoScan_Proyecto_Capstone_Ampliado.pptx) |
| KPIs propuestos | < 2 s por inferencia, ≥ 90 % de pureza, −28 % de contaminación cruzada, 100 % de trazabilidad RETC | Diapositiva 15 del mismo PPT |
| Diferencial | IA aplicada + ingeniería de datos + diseño centrado en el usuario para una exigencia legal real (Ley REP) | Diapositiva 18 del mismo PPT |
| Reflexión individual | Innovación descrita dentro del diario de Fase 1 | [`Diaz_Bruno_1.2_APT122_DiarioReflexionFase1.docx`](../../Fase%201/Diaz_Bruno_1.2_APT122_DiarioReflexionFase1.docx) |

## 2. Lo que efectivamente quedó implementado

| Innovación verificable | Cómo se observa en `main` | Evidencia |
|---|---|---|
| Clasificación con YOLO11n en una PWA | Foto → 3 clases (Aluminio, Cartón, Plástico) → instrucciones, sin fricción de login | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §§1 y 4 |
| Sesión anónima con persistencia | `id_sesion` en `localStorage`; escaneos e inferencias en MySQL | [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) |
| Impacto educativo derivado de datos reales | Agua, CO₂ y residuos desde los últimos 30 días de `ecoscan.escaneos`; sin sliders | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §6 |
| Mapa y trivia en el mismo flujo | 35 puntos limpios con filtros; 25 preguntas con avance automático por escaneo | [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §4 |
| Trazabilidad técnica completa | dataset → modelo → API → MySQL → frontend → BPMN → Jira | [`TRAZABILIDAD_DATOS.md`](../docs/TRAZABILIDAD_DATOS.md) |
| Entrega reproducible | Docker Compose con 3 servicios `healthy` y CI | [`EVIDENCIA_DOCKER.md`](../docs/evidencia/EVIDENCIA_DOCKER.md) |

## 3. Lo que quedó como propuesta, no como innovación entregada

- Dashboard B2B, reportería RETC y tablero de pureza: no están en `main`
  ([`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §2.2).
- Piloto en punto limpio, pureza ≥ 90 % y reducción real de contaminación cruzada: no hay
  medición en terreno; UAT/SUS siguen pendientes
  ([`PROTOCOLO_UAT_SUS.md`](../docs/pruebas/PROTOCOLO_UAT_SUS.md)).
- Integración con Sistemas Colectivos (GRANSIC) y despliegue escalable: aparecen en los
  próximos pasos de la diapositiva 18, no como funcionalidad implementada.
- Umbrales por clase y nivel "Posible": viven en una rama sin merge; **no** se presentan.

**Conclusión:** el valor innovador verificable es la combinación de visión computacional,
PWA sin fricción, persistencia real y trazabilidad. Los KPIs de negocio del PPT son metas
declaradas, no resultados medidos.
