# Entregables — EcoLearn / EcoScan

Aquí están los 17 entregables de la retroalimentación, con un solo archivo por
contenido. Los `.md` salen de documentos ya versionados en
[`../docs/entregables/`](../docs/entregables/) o en
[`../docs/ARQUITECTURA.md`](../docs/ARQUITECTURA.md); los `.docx` son el respaldo en
Word. Las variantes duplicadas con tilde se retiraron el 03-12-2026 y no se agregaron
funcionalidades nuevas.

| # | Punto revisado | Archivo en este directorio | Fuente original |
|---:|---|---|---|
| 1 | Documento de inicio de proyecto (+ alcance MVP) | `Documento de Inicio de Proyecto.md` / `.docx` | Fase 1 DOCX + [`PRODUCT_VISION.md#alcance-mvp`](../docs/entregables/PRODUCT_VISION.md#alcance-mvp) |
| 2 | Metodología | `Metodologia.md` / `.docx` | [`METODOLOGIA.md`](../docs/entregables/METODOLOGIA.md) |
| 3 | Product Vision | `Product Vision.md` / `.docx` | [`PRODUCT_VISION.md`](../docs/entregables/PRODUCT_VISION.md) |
| 4 | Product Backlog | `Product Backlog.md` / `.docx` | [`PRODUCT_BACKLOG.md`](../docs/entregables/PRODUCT_BACKLOG.md) |
| 5 | Sprint Backlog | `Sprint Backlog.md` / `.docx` | [`SPRINT_BACKLOG.md`](../docs/entregables/SPRINT_BACKLOG.md) |
| 6 | Definition of Done | `Definition of Done.md` / `.docx` | [`DEFINITION_OF_DONE.md`](../docs/entregables/DEFINITION_OF_DONE.md) |
| 7 | Retrospectivas | `Retrospectivas.md` / `.docx` | [`RETROSPECTIVAS.md`](../docs/entregables/RETROSPECTIVAS.md) |
| 8 | SRS (especificación de requisitos) | `SRS.md` / `.docx` | [`SRS.md`](../docs/entregables/SRS.md) |
| 9 | README del repositorio | [`README.md` del repo](../../README.md) y `README del repositorio.md` / `.docx` | Ya existía; ampliado en `main` |
| 10 | Arquitectura | `Arquitectura.docx` (fuente: [`ARQUITECTURA.md`](../docs/ARQUITECTURA.md)) | [`ARQUITECTURA.md`](../docs/ARQUITECTURA.md) |
| 11 | Modelo de datos | `Modelo de Datos.md` / `.docx` | [`MODELO_DE_DATOS.md`](../docs/entregables/MODELO_DE_DATOS.md) |
| 12 | Diagramas UML | `Diagramas UML.md` / `.docx` | [`DIAGRAMAS_UML.md`](../docs/entregables/DIAGRAMAS_UML.md) |
| 13 | Requisitos no funcionales | `Requisitos No Funcionales.md` / `.docx` | [`REQUISITOS_NO_FUNCIONALES.md`](../docs/entregables/REQUISITOS_NO_FUNCIONALES.md) |
| 14 | Docker | `Docker.md` / `.docx` | [`DOCKER.md`](../docs/entregables/DOCKER.md) |
| 15 | Pruebas | `Pruebas.md` / `.docx` | [`PRUEBAS.md`](../docs/entregables/PRUEBAS.md) |
| 16 | Manual técnico | `Manual Tecnico.md` / `.docx` | [`MANUAL_TECNICO.md`](../docs/entregables/MANUAL_TECNICO.md) |
| 17 | Innovación | `Innovacion.md` / `.docx` | [`INNOVACION.md`](../docs/entregables/INNOVACION.md) |

## Verificación local

Ejecutar desde este directorio:

```bat
verificar_entregables.bat
```

Y los archivos canónicos:

```powershell
powershell -ExecutionPolicy Bypass -File verificar_nombres_exactos.ps1
```

Ambos scripts imprimen `OK` o `FALTA` y terminan con el resumen de archivos presentes.

## Nombres canónicos y duplicados retirados

Se conserva una sola variante por contenido. Los nombres con tilde que pedía la pauta
quedan representados por el archivo canónico equivalente; no se mantienen copias
byte a byte. El detalle de cada retiro está en el
[`RESPALDO_DOCUMENTAL_REPOSITORIO.docx`](RESPALDO_DOCUMENTAL_REPOSITORIO.docx).

- `Metodología.md` / `.docx` y `Metodología declarada y justificada.md` / `.docx` → `Metodologia.md` / `.docx`.
- `SRS (especificación de requisitos).md` / `.docx` → `SRS.md` / `.docx`.
- `Manual técnico.md` / `.docx` → `Manual Tecnico.md` / `.docx`.
- `Innovación.md` / `.docx` → `Innovacion.md` / `.docx`.

`Arquitectura.md` se consolidó en [`../docs/ARQUITECTURA.md`](../docs/ARQUITECTURA.md);
en este directorio queda `Arquitectura.docx` como respaldo Word.

Los archivos `Chañillao_Williams_1.3`, `Diaz_Bruno_1.3` y `Mejias_Emanuel_1.3` tienen
el mismo texto de plantilla, pero se conservan los tres porque son entregas
individuales obligatorias de integrantes distintos; no son copias redundantes.
