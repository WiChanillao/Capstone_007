# Diagramas UML — EcoLearn / EcoScan

**Estado:** diagramas derivados del código y del esquema reales. BPMN 2.0 es otra notación
y está en [`bpmn/v3/`](../docs/bpmn/v3/README.md).

## 1. Casos de uso

```mermaid
flowchart LR
    Visitante["Visitante anónimo"]
    subgraph Sistema["EcoLearn PWA"]
        UC1(["Escanear residuo"])
        UC2(["Consultar puntos limpios"])
        UC3(["Ver impacto de 30 días"])
        UC4(["Jugar Desafío Verde"])
        UC5(["Guardar id_sesion anónimo"])
    end
    Visitante --> UC1
    Visitante --> UC2
    Visitante --> UC3
    Visitante --> UC4
    UC1 --> UC5
    UC3 --> UC5
    UC4 --> UC5
```

> Nota: se usa `flowchart` de Mermaid porque `usecaseDiagram` no es compatible con el
> renderizador de GitHub. La semántica sigue siendo de casos de uso.

Fuente: [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §§1 y 4. No hay login,
roles ni cuentas: el visitante es anónimo y `id_sesion` se guarda en `localStorage`.

## 2. Clases / componentes principales

```mermaid
classDiagram
    class App {
        +Menú Principal
        +navegación a 4 módulos
    }
    class EscanerIA {
        +cámara o galería
        +POST /predict
        +muestra confianza e instrucciones
    }
    class MapaPuntos {
        +Leaflet + OpenStreetMap
        +filtro por comuna y material
    }
    class SimuladorRM {
        +GET /db/impacto
        +galería de consejos y videos
    }
    class DesafioVerde {
        +25 preguntas
        +rondas de 5
        +avance desde escaneos
    }
    class FastAPIApp {
        +/predict
        +/health
        +/v1/models
        +middleware CORS y rate limit
    }
    class RutasDB {
        +14 endpoints /db
        +consultas parametrizadas
    }
    class PredictService {
        +valida imagen
        +ejecuta YOLO11n
        +umbral global 0,50
    }
    class MySQL {
        +15 tablas
        +escaneos
        +inferencia
        +sesion
    }

    App --> EscanerIA
    App --> MapaPuntos
    App --> SimuladorRM
    App --> DesafioVerde
    EscanerIA --> FastAPIApp
    MapaPuntos --> RutasDB
    SimuladorRM --> RutasDB
    DesafioVerde --> RutasDB
    FastAPIApp --> PredictService
    FastAPIApp --> RutasDB
    PredictService --> MySQL
    RutasDB --> MySQL
```

Fuentes: [`main.py`](../ecoscan-backend/main.py), [`rutas_db.py`](../ecoscan-backend/rutas_db.py),
[`App.jsx`](../ecoscan-frontend/src/App.jsx) y
[`01_schema.sql`](../docker/mysql/init/01_schema.sql).

## 3. Secuencia de reconocimiento

```mermaid
sequenceDiagram
    actor U as Visitante anónimo
    participant F as Frontend React
    participant A as FastAPI /predict
    participant Y as YOLO11n best.pt
    participant D as MySQL ecoscan

    U->>F: Elige foto o usa cámara
    F->>F: Reduce imagen localmente
    F->>A: POST /predict (file, id_sesion opcional)
    A->>A: Valida MIME, tamaño, EXIF y nitidez
    A->>Y: Inferencia
    Y-->>A: Cajas con confianza >= 0,50
    A->>D: INSERT sesion / escaneos / inferencia
    D-->>A: Confirmación transaccional
    A-->>F: Detecciones, conteo e instrucciones
    F-->>U: Muestra material, confianza y pasos
    F->>D: GET /db/impacto (vía /api)
    D-->>F: Impacto de últimos 30 días
```

Fuente: [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §5 y
[`ARQUITECTURA.md`](../docs/ARQUITECTURA.md) (diagrama de secuencia canónico).

## Notación

- Los diagramas son **UML en Mermaid**: casos de uso, clases y secuencia.
- El diagrama de componentes y despliegue canónico está en [`ARQUITECTURA.md`](../docs/ARQUITECTURA.md).
- Los 14 flujos de negocio están en BPMN 2.0, no en UML: [`bpmn/v3/`](../docs/bpmn/v3/README.md).
