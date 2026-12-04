# Prueba de aceptación y usabilidad de EcoLearn

> **Estado (03-12-2026):** no ejecutada con participantes externos. Diferida a la próxima entrega
> con la evidencia funcional disponible; ver [`CIERRE_UAT_SUS.md`](CIERRE_UAT_SUS.md).
> Este documento queda como protocolo listo para reabrir si se consiguen participantes.
>
> Registrar el commit, fecha, entorno y versión del modelo antes de empezar.

## Sesión de prueba

### Archivos para aplicar y registrar

- [Protocolo UAT formal (Word)](EcoLearn_UAT_Formal.docx): procedimiento,
  responsabilidades, condiciones de entrada/salida y acta pendiente de aprobación.
- [Registro UAT (Excel)](EcoLearn_UAT_Registro.xlsx): contexto, cuatro casos,
  registro por tarea, incidencias y acta; sin resultados cargados.
- [Plantilla SUS (Excel)](EcoLearn_SUS.xlsx): diez preguntas, respuestas
  de 1 a 5 y cálculo automático para cuestionarios completos.
- [Demostración SUS simulada (Excel)](simulacion/EcoLearn_SUS_SIMULADO.xlsx):
  100 identificadores ficticios SIM-01 a SIM-100, respuestas aleatorias
  uniformes de 1 a 5 (semilla 701), sin fechas de sesión. **No son personas
  reclutadas ni evidencia de UAT/SUS ejecutada.** El resumen es exclusivamente
  simulado; no debe mezclarse con respuestas reales.

El Word formal complementa este protocolo; los criterios de las cuatro tareas
se conservan. Ninguno de estos archivos cambia el cierre histórico ni acredita
aceptación del producto. Excel recalcula los puntajes al abrir los archivos.

Invitar a personas que no hayan desarrollado EcoLearn. Usar identificadores anónimos como P01. Cada persona completa las tareas en el teléfono o computador que normalmente usaría. Registrar lo que hace, cuánto demora y dónde pide ayuda. Entregar la misma consigna a todas las personas.

| Tarea | Se considera completada si la persona… |
|---|---|
| Escanear una lata, plástico o cartón | Obtiene un resultado e identifica la recomendación de reciclaje. |
| Recuperarse tras una foto difícil | Entiende el mensaje y decide cómo mejorar la foto o cambiar el objeto. |
| Encontrar un punto limpio | Filtra por comuna y material, elige un punto e identifica qué información necesita confirmar. |
| Interpretar su avance | Explica qué representa su escaneo en el Eco-Simulador o en el Desafío Verde. |

Escala observacional de la tarea: completada sin ayuda, completada con ayuda o incompleta. Anotar el impedimento y distinguir problemas de comprensión, disponibilidad del servicio y clasificación.

| Participante | Tarea | Resultado | Tiempo | Dificultad observada | Acción propuesta |
|---|---|---|---|---|---|
| | | | | | |

## Diez escenarios para próximas sesiones (no ejecutados)

Los perfiles SIM son ficticios: describen situaciones que se pueden probar, no personas reclutadas ni resultados. Priorizar SIM-02 y SIM-05 por la [experiencia comunicada de P01](CIERRE_UAT_SUS.md). Mantener las cuatro tareas comunes para comparar sesiones y registrar por separado cualquier escenario adicional.

| ID y perfil | Consigna | Qué observar |
|---|---|---|
| SIM-01 · Primera vez reciclando | Escanea una caja de cartón. ¿Qué harías con ella? | Si identifica una acción además del nombre del material. |
| SIM-02 · Cámara con poca luz | Fotografía una lata con poca luz. Si no puedes identificarla, intenta resolverlo. Después repite con más luz. | Mensaje, reintento espontáneo y resultado con la misma lata; distinguir si necesitó ayuda. |
| SIM-03 · Conexión lenta | Con una conexión lenta, sube una foto de una botella de plástico. | Si reconoce la espera o un error y si repite el envío. |
| SIM-04 · Sin geolocalización | Sin compartir tu ubicación, busca un punto en tu comuna. | Si encuentra la información mediante búsqueda manual. |
| SIM-05 · Comuna fuera de cobertura | Busca un lugar para reciclar en una comuna que no figure en el listado. ¿Qué concluyes? | Si distingue falta de datos de inexistencia de puntos. |
| SIM-06 · Material fuera del modelo | Intenta identificar una botella de vidrio. | Si comprende el límite de las tres clases y si aparece una recomendación incorrecta. |
| SIM-07 · Visita durante el almuerzo | Según el horario publicado, ¿te serviría ir a República 477 a las 13:30? | Si distingue el cierre entre turnos y la reapertura indicada; no acredita el horario en terreno. |
| SIM-08 · Material por confirmar | Elige un punto para llevar una lata de aluminio. ¿Qué confirmarías antes de salir? | Si diferencia un material verificado de uno pendiente. |
| SIM-09 · Uso del listado | Sin usar los marcadores del mapa, busca dónde llevar cartón. | Si encuentra dirección, comuna y horario o identifica la información ausente. |
| SIM-10 · Seguimiento del progreso | Escanea un residuo y explica qué cambió en el Eco-Simulador o el Desafío Verde. | Si distingue un escaneo registrado de una entrega física del residuo. |

## SUS y cierre

Después de usar EcoLearn, la persona indica su acuerdo con cada afirmación: **1 = totalmente en desacuerdo; 5 = totalmente de acuerdo**. Registrar las diez respuestas en orden, sin sugerir valores.

1. Creo que me gustaría usar este sistema con frecuencia.
2. Encontré el sistema innecesariamente complejo.
3. Pensé que el sistema era fácil de usar.
4. Creo que necesitaría ayuda de una persona con conocimientos técnicos para usar este sistema.
5. Encontré que las distintas funciones del sistema estaban bien integradas.
6. Pensé que había demasiadas inconsistencias en el sistema.
7. Imagino que la mayoría de las personas aprendería a usar este sistema muy rápidamente.
8. Encontré el sistema muy engorroso de usar.
9. Me sentí con mucha confianza al usar el sistema.
10. Necesité aprender muchas cosas antes de poder empezar a usar este sistema.

Para cada cuestionario completo, sumar `respuesta − 1` en los ítems impares y `5 − respuesta` en los pares. Multiplicar la suma por `2,5`: el resultado es una puntuación de 0 a 100, no un porcentaje de éxito. Si falta una respuesta, registrar el cuestionario como incompleto; no asignar un valor a partir de comentarios.

Aplicar el cuestionario SUS estándar al final, con sus diez preguntas y la escala original. Guardar las respuestas por identificador anónimo. Reportar número de participantes, puntuaciones agregadas y limitaciones de la muestra. Relacionar cada problema observado con una incidencia de Jira y volver a probar los cambios que afecten las tareas.

Evidencias previstas: plan y fecha de ejecución, matriz de tareas completada, resultados SUS anonimizados y vínculo a `REC-18` y `REC-70`. Los resultados quedan en blanco hasta la ejecución.
