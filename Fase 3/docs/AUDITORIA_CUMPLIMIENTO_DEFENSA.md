# Auditoría de cumplimiento para la defensa EcoLearn

**Fecha:** 03-12-2026  
**Alcance:** PPT/PDF entregados para la defensa, documentos de evaluación APT y
evidencia disponible en el repositorio. Esta auditoría no asigna calificaciones:
la pauta y la evaluación corresponden al equipo docente.

## Resultado ejecutivo

La entrega contiene una aplicación integrada, evidencia técnica y documental,
plan y matriz de pruebas, historial de gestión y una presentación de defensa.
La versión adjunta por el equipo tiene **41 diapositivas**: 26 principales y 15
anexos. Se incorporaron ese PPTX y su PDF de 41 páginas como archivos canónicos
del repositorio; se actualizaron las referencias que todavía indicaban 21
diapositivas.

Hay evidencia suficiente para explicar la solución, la arquitectura, los
procesos, el desarrollo del modelo y las pruebas realizadas. No todo puede
declararse cumplido: varios indicadores son individuales u orales; la
correspondencia con competencias oficiales y las contribuciones individuales
deben ser explicadas por cada integrante. UAT/SUS externos, la meta del modelo,
la confirmación en terreno y el despliegue productivo permanecen pendientes.

## Cotejo de la pauta

El detalle de los 30 indicadores de Ev1, Ev2 y Ev3 está en
[`REVISION_PAUTA_APT.md`](REVISION_PAUTA_APT.md). Esta tabla resume el resultado
contra esa pauta y la evidencia disponible:

| Evaluación | Resultado | Evidencia / pendiente concreto |
|---|---|---|
| Ev1-1, relevancia del proyecto | Con evidencia | PPT láminas 2–5 y documentación del objetivo y público. |
| Ev1-2, competencias del perfil de egreso | Parcial | Falta que cada integrante relacione competencias con el nombre exacto del perfil oficial y una evidencia propia. |
| Ev1-3, intereses profesionales | Individual | Cada integrante debe explicar su motivación con un ejemplo propio de su diario y aporte. |
| Ev1-4, factibilidad | Con evidencia | Alcance delimitado, stack disponible y ejecución local documentada. |
| Ev1-5, objetivos | Parcial | Explicar la evolución entre propuesta inicial, alcance realizado y objetivos evaluados. |
| Ev1-6, metodología | Parcial/con evidencia | Jira y CRISP-DM tienen soporte; Scrum fue parcial y no hay evidencia suficiente de control WIP/Scrumban. |
| Ev1-7, plan de trabajo | Parcial | Hay sprints, fechas y retrospectiva; deben explicar recursos, facilitadores, obstáculos y diferencias con el plan inicial. |
| Ev1-8, evidencias | Con evidencia | Código, SQL, matriz, notebook, capturas, Docker y demostración están vinculados en la documentación. |
| Ev1-9, redacción y referencias | Revisión final | Revisar ortografía, nombres, citas y enlaces de la versión que se expondrá. |
| Ev1-10, plantilla de informe | No verificable aquí | Cotejar el informe final con la plantilla docente y confirmar que sea la versión que se entregará. |
| Ev1-11, exposición y preguntas | Oral | Se prepara mediante ensayo; no se puede acreditar solo con archivos. |
| Ev1-12, plan y tiempos | Parcial | Se documentan cuatro sprints ejecutados frente a cinco planificados; expliquen la desviación con fechas y evidencia. |
| Ev1-13, colaboración | Individual/equipo | Diarios y retrospectiva aportan contexto; confirmar ejemplos y participación con todos los integrantes. |
| Ev2-1, metodología implementada | Con evidencia, con límite | Jira, sprints, retrospectivas y CRISP-DM; no afirmar control de WIP no medido. |
| Ev2-2, documentación, programación y datos | Con evidencia | Aplicación React/FastAPI, esquema MySQL, Docker, notebook, pruebas y evidencia. |
| Ev2-3 y Ev2-4, intereses y competencias | Individual/parcial | Requieren motivación y mapeo personal de cada integrante a competencias del perfil oficial. |
| Ev2-5, lenguaje técnico | Con evidencia | PPT, arquitectura, plan y resultados emplean terminología disciplinar; explicar bien cada métrica. |
| Ev2-6, redacción | Revisión final | Revisión final del informe y PPT por el equipo. |
| Ev2-7, estructura, nombres y Git | Parcial | El paquete está versionado; cotejar los 17 nombres literales de la guía y el formato exigido por el docente. |
| Ev2-8 y Ev2-10, exposición y colaboración | Oral/individual | Ensayar el flujo y repartir preguntas y explicación de aportes sin atribuir trabajo ajeno. |
| Ev2-9, equidad de aportes | Parcial | Vincular por integrante ticket/tarea, artefacto y evidencia real. Los commits solos no demuestran equidad. |
| Ev3-1, presentación del proyecto | Con evidencia, sujeto a ensayo | Presentación de 41 láminas sincronizada con el archivo adjunto; practicar selección de anexos y tiempo. |
| Ev3-2, evidencias del proyecto | Con evidencia técnica | Matriz oficial, pruebas, Docker, demo y modelo; aclarar el alcance de cada evidencia y las brechas pendientes. |
| Ev3-3 y Ev3-7, respuestas y dominio | Oral/individual | Cada integrante debe conocer arquitectura, decisiones, límites y sus propios aportes. |
| Ev3-4, formato y duración | Pendiente de confirmar | La duración requerida no consta en los archivos revisados; confirmarla en convocatoria o con el docente y cronometrar. |
| Ev3-5, claridad y precisión | Oral | Ensayar explicación breve de foto → detección → registro → impacto/avance y de las métricas. |
| Ev3-6, entrega documental y Git | Parcial/con evidencia | El repositorio contiene las fases y documentos; verificar los nombres, plantilla y archivos definitivos contra la instrucción docente. |

## Verificaciones y correcciones realizadas

1. El PPTX adjunto en Descargas tiene 41 diapositivas y el PDF revisado tiene
   41 páginas. Se copiaron como
   [`presentacion/EcoLearn_Defensa_Final.pptx`](presentacion/EcoLearn_Defensa_Final.pptx)
   y [`presentacion/EcoLearn_Defensa_Final.pdf`](presentacion/EcoLearn_Defensa_Final.pdf).
2. Se corrigió el conteo desactualizado de 21 diapositivas en
   [`../README.md`](../README.md) y [`ENTREGA.md`](ENTREGA.md).
3. Se corrigió en [`DECISIONES.md`](DECISIONES.md) la nota obsoleta que decía
   que la configuración CSP de Swagger/ReDoc aún no estaba en `main`; se
   verificó contra `ecoscan-backend/main.py`.
4. Se dispone de matriz de 97 casos, plan técnico, informe de pruebas y paquete
   UAT/SUS. La plantilla real de SUS está vacía; el Excel de 100 respuestas
   está marcado como simulado y no se cuenta como validación de usuarios.

## Resultados que deben mantenerse separados

- **Métrica oficial histórica:** `mAP@50 = 0,562` en validación; la meta `0,65`
  sigue sin alcanzarse.
- **Corrida del cuaderno que aparece en el PPT:** `0,646` en validación y
  `0,481` en test. No sustituye la métrica oficial ni representa una sola
  medición.
- **CP-091:** 27/30 fotos correctas en una prueba puntual; no es mAP ni UAT.
- **Matriz de software:** 75 aprobados, 16 pendientes, 5 en progreso y 1 fallido
  de 97 al corte documentado; no son 97 pruebas automatizadas.
- **UAT/SUS:** sin ejecución formal externa ni puntuación SUS real.
- **Puntos limpios:** 25 registros externos sin verificación en terreno.
- **Producción:** la demostración es local con Docker Compose; no hay dominio
  productivo estable documentado.

## Pendientes que no se pueden completar solo desde el repositorio

1. Cada integrante confirma y presenta sus intereses, competencias oficiales
   y contribuciones concretas con evidencia propia.
2. El equipo coteja la plantilla/informe de entrega, los 17 nombres requeridos
   y la duración oficial de la defensa; realiza un ensayo cronometrado.
3. UAT/SUS con personas reales, si el docente lo exige o el equipo decide
   reabrirlo. No rellenar con datos ficticios.
4. Confirmación de los 25 puntos externos en terreno, mejora/evaluación futura
   del modelo, dominio/CORS de producción, rotación de credenciales históricas
   por su responsable y control WIP medido si se desea afirmar Scrumban.

### Lista final del equipo

- [ ] Confirmar que este PPTX/PDF son los archivos que se expondrán y entregar
      el enlace desde el equipo donde harán la defensa.
- [ ] Revisar el tiempo oficial y ensayar la versión de 26 láminas principales;
      reservar las 15 láminas restantes como anexos.
- [ ] Asignar quién explica cada sección y preparar aportes individuales
      verificables.
- [ ] Revisar funcionamiento de la demo en el equipo y red que se usarán.
- [ ] No presentar simulaciones, metas o registros aproximados como resultados
      reales verificados.
