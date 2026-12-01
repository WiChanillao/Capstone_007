# Acta de retrospectiva del equipo — EcoLearn / EcoScan

**Fecha de consolidación:** 01-12-2026

**Participantes:** Bruno Díaz, Emanuel Mejías y Williams Chañillao.

**Periodo revisado:** Fases 1, 2 y 3 (septiembre–noviembre de 2026).

**Fuente:** 9 diarios de reflexión individual (3 por fase), ticket `REC-61`, tablero
`REC` y [`RETROSPECTIVAS.md`](RETROSPECTIVAS.md).

> Este documento consolida la reflexión que ya estaba registrada en los diarios y en
> `REC-61`. No atribuye una reunión nueva ni acuerdos que no aparezcan en esa evidencia.
> Su objetivo es dejar un acta única de cierre, sin borrar el registro individual.

## 1. Qué funcionó

| Aspecto | Evidencia | Lectura del equipo |
|---|---|---|
| Apoyo mutuo y complementariedad | Bruno: “pudimos compartir conocimientos, apoyarnos cuando surgían problemas y dividir las tareas según las habilidades de cada integrante”. Williams: “el apoyo mutuo, la buena disposición para resolver problemas juntos y cómo nos complementamos según las habilidades de cada uno”. | El equipo se organizó por fortalezas y se sostuvo cuando aparecieron trabas. |
| Aprendizaje aplicado | Emanuel: “lo positivo es lo que logramos hacer sin saber tanto”. Bruno: el proyecto “me ayudó a comprender mejor cómo se desarrolla un proyecto informático desde su planificación hasta su implementación”. | El proyecto obligó a aprender herramientas nuevas y a integrarlas en un producto real. |
| Trazabilidad del avance | Jira con 161 issues y 5 épicas; diarios de las tres fases; `REC-61`; matriz de 97 casos de prueba. | El avance quedó registrado y se puede reconstruir sin depender de la memoria del equipo. |

## 2. Qué nos costó

| Dificultad | Evidencia | Efecto observado |
|---|---|---|
| Coordinar horarios y sostener la comunicación | Bruno: “fue complicado coordinar los tiempos de todos y mantener una comunicación constante”. Emanuel: “los tiempos fueron lo negativo”. | Algunas actividades se resolvieron tarde o de forma aislada. |
| Mantener registros y respaldos al día | Williams: “al principio nos costó coordinar y mantener al día nuestros registros de avance”. Emanuel: “la coordinación de computadoras… pasar un proyecto de un computador a otro es un tema”. | Se perdió tiempo reconstruyendo versiones y unificando documentación. |
| Integrar módulos desarrollados por separado | Bruno (Fase 2): “en ocasiones tendemos a trabajar de forma aislada en nuestros propios módulos”. Emanuel (Fase 2): “aumentar la frecuencia de sincronización en Git y unificar las versiones técnicas en Jira y la documentación”. | La integración exigió pruebas y ajustes adicionales. |
| Brecha del modelo | `mAP@50 = 0,562` en validación frente a la meta `≥ 0,65`; validación pequeña, con 16 instancias de aluminio. | La meta no se alcanzó y se mantiene declarada como deuda técnica. |
| Scrum aplicado parcialmente | No hay evidencia versionada de límite de WIP, tiempo de ciclo ni reglas formales de “pull”. | Se reporta como **Scrumban parcial**, no como Scrum completo. |

## 3. Acuerdos de mejora

| Acuerdo | Responsable | Cuándo se aplica | Cómo se verifica |
|---|---|---|---|
| Hacer revisiones periódicas y avisar las trabas a tiempo | Equipo | Desde el próximo proyecto | Reunión breve registrada y bloqueos anotados en el tablero. |
| Registrar y respaldar cada avance desde el primer día | Williams y equipo | Desde el inicio de cada fase | Commit, diario o evidencia con fecha. |
| Revisar el trabajo de otro integrante antes de integrarlo | Bruno y Emanuel | Antes de cada merge | Pull request o revisión cruzada registrada. |
| Unificar Jira y documentación en una sola versión | Emanuel | Cada cierre de sprint | Ticket y documento con la misma decisión. |
| Declarar el alcance real y separar lo entregado de lo pendiente | Equipo | En cada entrega | Sección de alcance y deuda en el README. |
| Medir WIP y tiempo de ciclo si se vuelve a usar Scrum | Equipo | Próximo proyecto | Tablero con columnas y fechas de entrada/salida. |

## 4. Conclusión

El equipo valora el apoyo mutuo, la división por habilidades y el aprendizaje técnico. La
principal debilidad fue la coordinación de tiempos, registros y respaldos, junto con la
integración de módulos. La retrospectiva no cambia los resultados: el modelo quedó en
`0,562` de `mAP@50`, la UAT/SUS no se ejecutó con participantes externos y la gestión se
declara como Scrumban parcial.

Los acuerdos de la tabla quedan como mejoras para el próximo proyecto. No se presentan
como acciones ya ejecutadas.

## 5. Evidencia usada

- [`RETROSPECTIVAS.md`](RETROSPECTIVAS.md) — índice de la evidencia y límites.
- `REC-61` — “Retrospectiva del proyecto: problemas y soluciones”, en
  [`INVENTARIO_REC.csv`](../jira/INVENTARIO_REC.csv).
- Diarios de Fase 1, 2 y 3 de Bruno Díaz, Emanuel Mejías y Williams Chañillao.
- [`DOCUMENTACION_GENERAL.md`](../DOCUMENTACION_GENERAL.md) — alcance y deuda.
- [`CIERRE_UAT_SUS.md`](../pruebas/CIERRE_UAT_SUS.md) — cierre formal de UAT/SUS.

**Límite:** no existe un acta de una sesión única con fecha, hora y firma. Esta acta es la
consolidación de la evidencia disponible y así queda declarado.
