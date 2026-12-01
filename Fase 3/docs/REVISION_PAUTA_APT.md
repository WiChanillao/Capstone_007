# EcoLearn · Revisión de la pauta APT

Fuente: Pauta Evaluacion Entrega1-2-3.xlsx, hojas Pauta Ev1, Pauta Ev2 y Pauta Ev3. Los estados describen la evidencia disponible y los pendientes. La calificación corresponde a la evaluación docente.

## Evidencia técnica de referencia

- [Arquitectura actual](ARQUITECTURA.md), [documentación general](DOCUMENTACION_GENERAL.md) y [entrega](ENTREGA.md).
- [Plan técnico](pruebas/PLAN_DE_PRUEBAS_EcoLearn.md) y [matriz oficial](pruebas/MATRIZ_DE_PRUEBAS_EcoLearn_Oficial.xlsx). La matriz contiene 97 casos. El plan histórico de 40 casos sigue siendo fuente de criterios.
- [Cuaderno CRISP-DM](crisp-dm/CrispDM_Ecolearn.ipynb) y [auditoría Jira](AUDITORIA_JIRA.md). El valor oficial documentado es mAP@50 = 0,562 en validación, frente a 0,65 de meta. UAT y SUS no se ejecutaron con participantes externos y se cerraron por alcance el 01-12-2026. No se acredita el control de WIP con la evidencia disponible.

## Pauta Ev1

| Indicador | Peso | Revisión | Evidencia o acción pendiente |
|---|---:|---|---|
| 1) Describe brevemente en qué consiste el Proyecto APT, justificando su relevancia para el campo laboral de su carrera. | 10% | Evidencia | README y documentación general. Explicar el valor profesional de integrar visión, software y datos. |
| 2) Relaciona el Proyecto APT con las competencias del perfil de egreso de su Plan de Estudio. | 5% | Parcial | Autoevaluaciones de Fase 1. Vincular competencias con el nombre exacto del perfil oficial y una evidencia por competencia. |
| 3) Relaciona el Proyecto APT con sus intereses profesionales. * | 10% | Individual | Diario de Fase 1. Cada integrante debe explicar su motivación con un aporte propio. |
| 4) Argumenta por qué el proyecto es factible de realizarse en el marco de la asignatura. | 5% | Evidencia | Fase 1 y entorno Docker de Fase 3. Justificar factibilidad con recursos, alcance y restricciones. |
| 5) Formula objetivos claros, concisos y coherentes con la disciplina y la situación a abordar. | 5% | Parcial | Presentación de Fase 1 y decisiones de Fase 3. Distinguir objetivos iniciales de los que efectivamente se evaluaron. |
| 6) Propone una metodología de trabajo que permite alcanzar los objetivos propuestos y es pertinente con los requerimientos disciplinares. | 10% | Evidencia | Jira para gestión por sprints y tablero. Cuaderno CRISP-DM para datos y modelo. Control de flujo Scrumban sin evidencia suficiente. |
| 7) Establece un plan de trabajo para su proyecto APT considerando los recursos, duración, facilitadores y obstaculizadores en el desarrollo de las actividades. | 10% | Parcial | Plan histórico y backlog. Acreditar recursos, duración, facilitadores y obstáculos con el plan entregado. |
| 8) Determina evidencias, justificando cómo estas dan cuenta del logro de las actividades del Proyecto APT. | 5% | Evidencia | Relacionar PNG, cuaderno, SQL, pruebas y demo con la actividad y el resultado que respaldan. |
| 9) Utiliza reglas de redacción, ortografía (literal, puntual, acentual) y las normas para citas y referencias. | 5% | Revisión final | Chequear referencias, ortografía y citas externas en informe y presentación. |
| 10) Cumple completando el contenido del informe de presentación del proyecto de acuerdo a la plantilla entregada. | 5% | Revisión final | Cotejar portada y secciones del informe entregado con la plantilla docente. |
| 11) Expone el tema utilizando un lenguaje técnico disciplinar al presentar la propuesta y responde evidenciando un manejo de la información.* | 10% | Oral | Explicar los objetivos y justificar las decisiones con la arquitectura y el alcance. |
| 12) Desarrolla un plan de trabajo que permita el logro de los objetivos propuestos del proyecto de acuerdo a los tiempos para su desarrollo. | 10% | Parcial | Usar los sprints históricos y las fechas reales para explicar desviaciones respecto del plan inicial. |
| 13) Colaboración y trabajo en equipo. * | 10% | Individual | Diarios, tickets y evidencias de colaboración. Confirmar participación con el equipo. |

## Pauta Ev2

| Indicador | Peso | Revisión | Evidencia o acción pendiente |
|---|---:|---|---|
| 1) Implementa una metodología que permite el logro de los objetivos propuestos, de acuerdo a los estándares de la disciplina. | 10% | Evidencia | Backlog, tablero, sprints históricos, retrospectiva REC-61 y cuaderno CRISP-DM. |
| 2) Genera evidencias que dan cuenta del cumplimiento del Proyecto CAPSTONE, en relación a documentación, programación y almacenamiento de datos, de acuerdo a lo planificado por el equipo y que cumpla con estándares de desarrollo de la industria. | 20% | Evidencia | Código React/FastAPI, SQL y esquema de Docker, cuaderno, PNG de Fase 2 y matriz oficial de pruebas. |
| 3) Relaciona el Proyecto APT con sus intereses profesionales. * | 5% | Individual | Diario de Fase 2 y ejemplo verificable de un aporte asociado a intereses profesionales. |
| 4) Relaciona el Proyecto APT con las competencias del perfil de egreso de su Plan de Estudio. | 5% | Parcial | Diarios y autoevaluación. Cruzar cada competencia con el perfil oficial y un artefacto propio. |
| 5) Utiliza de manera precisa el lenguaje técnico en los entregables de acuerdo con lo requerido por la disciplina. | 5% | Evidencia | Arquitectura y cuaderno distinguen detección, escaneo, inferencia y evaluación en validación. |
| 6) Utiliza correctamente las reglas de redacción, ortografía (literal, puntual, acentual) y las normas para citas y referencias. | 5% | Revisión final | Revisar citas y redacción en el informe que se entregará. |
| 7) Entrega la documentación y evidencias requerida por la asignatura de acuerdo a la estructura y nombres solicitados, guardando todas las evidencias de avances en Git. | 15% | Parcial | Git contiene las tres fases. Contrastar nombres y archivos finales contra la guía docente y revisar el estado de publicación. |
| 8) Expone el tema utilizando un lenguaje técnico disciplinar al presentar la propuesta y responde evidenciando un manejo de la información. * | 10% | Oral | Preparar explicación y demostración de un flujo técnico con su evidencia. |
| 9) Generan evidencias claras dentro del repositorio del aporte de cada uno de los integrantes del equipo que permitan identificar la equidad en el trabajo y la participación de cada estudiante. | 15% | Parcial | Vincular por integrante al menos un ticket, artefacto verificable y commit o evidencia equivalente. Los commits por sí solos no acreditan equidad. |
| 10) Colaboración y trabajo en equipo. * | 10% | Individual | Acreditar coordinación con diarios, tickets, revisión de aportes y retrospectiva. |

## Pauta Ev3

| Indicador | Peso | Revisión | Evidencia o acción pendiente |
|---|---:|---|---|
| 1) Presenta el proyecto considerando la relevancia, objetivos, metodología y desarrollo, de acuerdo a los estándares de calidad de la disciplina. | 15% | Parcial | Presentación, arquitectura y documentación general. Alinear el relato de la defensa con los módulos entregados y el alcance actual. |
| 2) Presenta las evidencias del Proyecto APT, dando cuenta del cumplimiento de los objetivos y de acuerdo a los estándares de la disciplina. | 25% | Evidencia | Demostrar foto → detección → escaneo → impacto y avance. Usar matriz oficial de 97 casos, evidencia Docker y métrica oficial de validación, con sus limitaciones. |
| 3) Responde las preguntas realizadas por la comisión, cumpliendo con los estándares de calidad de la disciplina. | 20% | Oral | Preparar respuestas sobre precisión, persistencia, sesiones anónimas, límites de Scrumban y compromisos de alcance. |
| 4) Expone el Proyecto APT, considerando el formato y el tiempo establecido para la presentación. | 5% | Oral | Confirmar duración y formato con la guía o docente y cronometrar un ensayo. |
| 5) Expresa sus ideas con fluidez, claridad y precisión, utilizando lenguaje técnico propio de la disciplina. | 5% | Oral | Ensayar una explicación fluida de la métrica y del efecto del escaneo en la app. |
| 6) Entrega la documentación y evidencias requerida por la asignatura de acuerdo a la estructura y nombres solicitados, guardando todas las evidencias de avances en Git. | 20% | Parcial | Usar README de entrega, archivos de las tres fases y referencias Git. Comprobar versión final, nombres y evidencia antes de entregar. |
| 7) Expone el tema utilizando un lenguaje técnico disciplinar al presentar la propuesta y responde evidenciando un manejo de la información. * | 10% | Oral | Cada integrante debe explicar sus contribuciones y responder preguntas con evidencia verificable. |

## Antes de entregar

1. Seleccionar la versión final del informe y la presentación y cotejarla con la plantilla, los nombres y el tiempo informados por la asignatura.
2. Cada integrante valida sus propios intereses, competencias y aportes con evidencias reales.
3. Ensayar la demostración y las preguntas. Presentar la brecha del modelo (`0,562 < 0,65`) y declarar que UAT/SUS se cerró por alcance, sin resultados de usuarios externos.
