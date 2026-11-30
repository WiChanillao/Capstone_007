# Entregables para verificación por lote — EcoLearn / EcoScan

Este directorio existe para que un script/batch que revise nombres de archivos encuentre los
17 ítems de la retroalimentación con nombres literales. Cada `.md` es copia de un documento
ya versionado en [`../docs/entregables/`](../docs/entregables/) o en
[`../docs/ARQUITECTURA.md`](../docs/ARQUITECTURA.md); cada `.docx` se generó desde ese mismo
contenido. **No se inventó funcionalidad.**

| # | Ítem del profesor | Archivo en este directorio | Fuente original |
|---:|---|---|---|
| 1 | Documento de inicio de proyecto (+ alcance MVP) | `Documento de Inicio de Proyecto.md` / `.docx` | Fase 1 DOCX + [`PRODUCT_VISION.md#alcance-mvp`](../docs/entregables/PRODUCT_VISION.md#alcance-mvp) |
| 2 | Metodología | `Metodologia.md` / `.docx` y alias exacto `Metodología.md` / `.docx` | [`METODOLOGIA.md`](../docs/entregables/METODOLOGIA.md) |
| 3 | Product Vision | `Product Vision.md` / `.docx` | [`PRODUCT_VISION.md`](../docs/entregables/PRODUCT_VISION.md) |
| 4 | Product Backlog | `Product Backlog.md` / `.docx` | [`PRODUCT_BACKLOG.md`](../docs/entregables/PRODUCT_BACKLOG.md) |
| 5 | Sprint Backlog | `Sprint Backlog.md` / `.docx` | [`SPRINT_BACKLOG.md`](../docs/entregables/SPRINT_BACKLOG.md) |
| 6 | Definition of Done | `Definition of Done.md` / `.docx` | [`DEFINITION_OF_DONE.md`](../docs/entregables/DEFINITION_OF_DONE.md) |
| 7 | Retrospectivas | `Retrospectivas.md` / `.docx` | [`RETROSPECTIVAS.md`](../docs/entregables/RETROSPECTIVAS.md) |
| 8 | SRS (especificación de requisitos) | `SRS.md` / `.docx` y alias exacto `SRS (especificación de requisitos).md` / `.docx` | [`SRS.md`](../docs/entregables/SRS.md) |
| 9 | README del repositorio | [`README.md` del repo](../../README.md) y alias `README del repositorio.md` / `.docx` | Ya existía; ampliado en `main` |
| 10 | Arquitectura | `Arquitectura.md` / `.docx` | [`ARQUITECTURA.md`](../docs/ARQUITECTURA.md) |
| 11 | Modelo de datos | `Modelo de Datos.md` / `.docx` | [`MODELO_DE_DATOS.md`](../docs/entregables/MODELO_DE_DATOS.md) |
| 12 | Diagramas UML | `Diagramas UML.md` / `.docx` | [`DIAGRAMAS_UML.md`](../docs/entregables/DIAGRAMAS_UML.md) |
| 13 | Requisitos no funcionales | `Requisitos No Funcionales.md` / `.docx` | [`REQUISITOS_NO_FUNCIONALES.md`](../docs/entregables/REQUISITOS_NO_FUNCIONALES.md) |
| 14 | Docker | `Docker.md` / `.docx` | [`DOCKER.md`](../docs/entregables/DOCKER.md) |
| 15 | Pruebas | `Pruebas.md` / `.docx` | [`PRUEBAS.md`](../docs/entregables/PRUEBAS.md) |
| 16 | Manual técnico | `Manual Tecnico.md` / `.docx` y alias exacto `Manual técnico.md` / `.docx` | [`MANUAL_TECNICO.md`](../docs/entregables/MANUAL_TECNICO.md) |
| 17 | Innovación | `Innovacion.md` / `.docx` y alias exacto `Innovación.md` / `.docx` | [`INNOVACION.md`](../docs/entregables/INNOVACION.md) |

## Verificación local

Ejecutar desde este directorio:

```bat
verificar_entregables.bat
```

Y para comprobar los nombres **con tilde exacta**:

```powershell
powershell -ExecutionPolicy Bypass -File verificar_nombres_exactos.ps1
```

El script imprime `OK` o `FALTA` para cada nombre y termina con un resumen. Ambos verificadores
terminan con `RESULTADO: todos ... estan presentes.`

## Nombres exactos disponibles

Además de los 17 nombres base, se agregaron alias con tilde para que un batch que compare
cadenas encuentre el nombre literal del profesor:

- `Metodología.md` / `.docx` y `Metodología declarada y justificada.md` / `.docx` (ítem 2)
- `SRS (especificación de requisitos).md` / `.docx` (ítem 8)
- `README del repositorio.md` / `.docx` (ítem 9)
- `Manual técnico.md` / `.docx` (ítem 16)
- `Innovación.md` / `.docx` (ítem 17)

Las diferencias solo de mayúsculas (`Documento de inicio de proyecto`, `Modelo de datos`,
`Requisitos no funcionales`) no necesitan archivo doble: Windows no distingue mayúsculas en
nombres de archivo, así que `if exist` encuentra el archivo con cualquier capitalización.

Si el batch del profesor busca otra extensión (por ejemplo `.pdf`) o una ruta distinta, dime el
listado exacto y lo replico sin cambiar el contenido.
