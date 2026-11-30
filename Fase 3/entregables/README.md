# Entregables — EcoLearn / EcoScan

Aquí están los 17 archivos con los nombres que indicó la retroalimentación. Los `.md`
salen de documentos ya versionados en [`../docs/entregables/`](../docs/entregables/) o en
[`../docs/ARQUITECTURA.md`](../docs/ARQUITECTURA.md); los `.docx` tienen el mismo contenido
en Word. No se agregaron funcionalidades nuevas.

| # | Punto revisado | Archivo en este directorio | Fuente original |
|---:|---|---|---|
| 1 | Documento de inicio de proyecto (+ alcance MVP) | `Documento de Inicio de Proyecto.md` / `.docx` | Fase 1 DOCX + [`PRODUCT_VISION.md#alcance-mvp`](../docs/entregables/PRODUCT_VISION.md#alcance-mvp) |
| 2 | Metodología | `Metodologia.md` / `.docx` y `Metodología.md` / `.docx` | [`METODOLOGIA.md`](../docs/entregables/METODOLOGIA.md) |
| 3 | Product Vision | `Product Vision.md` / `.docx` | [`PRODUCT_VISION.md`](../docs/entregables/PRODUCT_VISION.md) |
| 4 | Product Backlog | `Product Backlog.md` / `.docx` | [`PRODUCT_BACKLOG.md`](../docs/entregables/PRODUCT_BACKLOG.md) |
| 5 | Sprint Backlog | `Sprint Backlog.md` / `.docx` | [`SPRINT_BACKLOG.md`](../docs/entregables/SPRINT_BACKLOG.md) |
| 6 | Definition of Done | `Definition of Done.md` / `.docx` | [`DEFINITION_OF_DONE.md`](../docs/entregables/DEFINITION_OF_DONE.md) |
| 7 | Retrospectivas | `Retrospectivas.md` / `.docx` | [`RETROSPECTIVAS.md`](../docs/entregables/RETROSPECTIVAS.md) |
| 8 | SRS (especificación de requisitos) | `SRS.md` / `.docx` y `SRS (especificación de requisitos).md` / `.docx` | [`SRS.md`](../docs/entregables/SRS.md) |
| 9 | README del repositorio | [`README.md` del repo](../../README.md) y `README del repositorio.md` / `.docx` | Ya existía; ampliado en `main` |
| 10 | Arquitectura | `Arquitectura.md` / `.docx` | [`ARQUITECTURA.md`](../docs/ARQUITECTURA.md) |
| 11 | Modelo de datos | `Modelo de Datos.md` / `.docx` | [`MODELO_DE_DATOS.md`](../docs/entregables/MODELO_DE_DATOS.md) |
| 12 | Diagramas UML | `Diagramas UML.md` / `.docx` | [`DIAGRAMAS_UML.md`](../docs/entregables/DIAGRAMAS_UML.md) |
| 13 | Requisitos no funcionales | `Requisitos No Funcionales.md` / `.docx` | [`REQUISITOS_NO_FUNCIONALES.md`](../docs/entregables/REQUISITOS_NO_FUNCIONALES.md) |
| 14 | Docker | `Docker.md` / `.docx` | [`DOCKER.md`](../docs/entregables/DOCKER.md) |
| 15 | Pruebas | `Pruebas.md` / `.docx` | [`PRUEBAS.md`](../docs/entregables/PRUEBAS.md) |
| 16 | Manual técnico | `Manual Tecnico.md` / `.docx` y `Manual técnico.md` / `.docx` | [`MANUAL_TECNICO.md`](../docs/entregables/MANUAL_TECNICO.md) |
| 17 | Innovación | `Innovacion.md` / `.docx` y `Innovación.md` / `.docx` | [`INNOVACION.md`](../docs/entregables/INNOVACION.md) |

## Verificación local

Ejecutar desde este directorio:

```bat
verificar_entregables.bat
```

Y los nombres con tilde:

```powershell
powershell -ExecutionPolicy Bypass -File verificar_nombres_exactos.ps1
```

Ambos scripts imprimen `OK` o `FALTA` y terminan con el resumen de archivos presentes.

## Nombres exactos disponibles

Dejé estas variantes porque la retroalimentación las escribió con tilde:

- `Metodología.md` / `.docx` y `Metodología declarada y justificada.md` / `.docx` (ítem 2)
- `SRS (especificación de requisitos).md` / `.docx` (ítem 8)
- `README del repositorio.md` / `.docx` (ítem 9)
- `Manual técnico.md` / `.docx` (ítem 16)
- `Innovación.md` / `.docx` (ítem 17)

Las diferencias de mayúsculas (`Documento de inicio de proyecto`, `Modelo de datos`,
`Requisitos no funcionales`) no necesitan otro archivo: Windows no distingue mayúsculas en
los nombres y `if exist` encuentra el archivo igual.

Si el profesor pide otro formato u otra carpeta, se agregará sin cambiar el contenido.
