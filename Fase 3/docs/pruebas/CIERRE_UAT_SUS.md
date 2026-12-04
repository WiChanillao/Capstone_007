# Cierre de UAT y SUS — EcoLearn / EcoScan

**Fecha de cierre:** 01-12-2026

**Estado al 01-12-2026:** no ejecutada con participantes externos. Se cierra documentalmente por
decisión de alcance del equipo.

**Seguimiento registrado el 03-12-2026.** El equipo comunicó la experiencia de una persona
que probó EcoLearn (P01). Según ese relato, su valoración general fue positiva. Indicó que
en ocasiones el escáner no detectaba bien el objeto y lo atribuyó a la iluminación. No se
ha comprobado la causa técnica. Sugirió ampliar la cobertura a más lugares.

Es retroalimentación cualitativa comunicada por el equipo. No se informó si P01 participó
en el desarrollo, qué recomendación obtuvo, si pudo recuperarse tras una detección fallida,
cuánto tardó o si necesitó ayuda. No se registraron resultados para las cuatro tareas ni
respuestas al SUS. La fecha indicada es la del registro, no la de ejecución de la prueba.

**Alcance de este documento:** registrar por qué no se ejecutó, qué evidencia existe en su
lugar y qué no se puede afirmar. No reemplaza una prueba de aceptación con usuarios.

## 1. Qué existía

- [`PROTOCOLO_UAT_SUS.md`](PROTOCOLO_UAT_SUS.md): cuatro tareas, escala observacional y
  cuestionario SUS de diez preguntas, listo para aplicar.
- `CP-091` en la matriz oficial: 30 fotos reales, **27/30 correctas (90 %)**.
- Matriz oficial de **97 casos** de prueba: 75 aprobados, 16 pendientes, 5 en progreso y
  1 fallido al momento de la auditoría.
- **8/8** pruebas de humo y **4** pruebas Cypress ejecutadas.
- Pruebas unitarias de backend y frontend en GitHub Actions.

## 2. Por qué no se ejecutó

La UAT/SUS requería personas que no hubieran desarrollado EcoLearn, una sesión guiada, el
registro de tiempos y la aplicación del cuestionario SUS. Esa coordinación no se consiguió
dentro del plazo de entrega. No se completó la matriz de participantes ni se obtuvieron
respuestas SUS.

No se inventaron participantes, tiempos ni puntajes. Tampoco se presenta el diagnóstico de
`n=14` como una encuesta SUS: el CSV de Fase 1 contiene 14 respuestas a 17 preguntas
sobre hábitos, barreras y preferencias de reciclaje. No registra uso del producto terminado.

## 3. Evidencia sustituta

| Evidencia | Qué demuestra | Qué no demuestra |
|---|---|---|
| `CP-091`: 27/30 fotos correctas (90 %) | El flujo de escaneo y clasificación funciona en una muestra de fotos reales. | No mide usabilidad ni comprensión de una persona externa. |
| 97 casos de la matriz oficial | Cobertura funcional, de API, base de datos, modelo, frontend e infraestructura. | No sustituye una sesión UAT. |
| 8/8 pruebas de humo y 4 Cypress | Los flujos principales responden en el entorno probado. | No miden satisfacción ni esfuerzo percibido. |
| Protocolo UAT/SUS | El instrumento quedó listo para aplicar. | No hay resultados que reportar. |

## 4. Qué no se puede afirmar

- No hay puntaje SUS.
- No hay porcentaje de tareas completadas por usuarios externos.
- No hay resultados observacionales de una sesión UAT externa documentada. El comentario
  cualitativo de P01 orienta las próximas pruebas de iluminación y cobertura.
- No hay validación en terreno de los 25 puntos limpios externos.
- No hay un piloto de cuatro semanas ni una medición de pureza en operación.

## 5. Estado y decisión para esta entrega

La UAT/SUS queda **diferida a la próxima entrega**. En esta entrega no se ejecuta ni se
declara cerrada: no hay participantes externos ni resultados SUS. Los tickets `REC-18` y
`REC-70` permanecen como trabajo pendiente de validación, no como pruebas ejecutadas.

En la próxima entrega, ejecutar el protocolo con participantes reales. Registrar fecha,
commit, entorno, versión del modelo, participantes anónimos, tareas, tiempos, dificultades
y respuestas SUS. No completar ni inferir datos antes de realizar esas sesiones.

## 6. Consecuencia para la defensa

La presentación debe declarar la brecha: hay validación funcional y técnica, pero UAT/SUS
con usuarios externos queda pendiente para la próxima entrega. Es una limitación real, no
un dato que se pueda completar con documentación.
