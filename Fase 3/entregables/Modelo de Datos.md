# Modelo de datos vigente — base `ecoscan`

El modelo se armó con el esquema real de `main`. El diagrama ER vigente representa las
15 tablas y distingue claves foráneas declaradas de asociaciones lógicas usadas por la app.

Fuente autoritativa: [`01_schema.sql`](../docker/mysql/init/01_schema.sql) y
[`02_seed.sql`](../docker/mysql/init/02_seed.sql). Diagrama vigente:
[`diagrama_relacional.png`](../docs/modelo-datos/diagrama_relacional.png). El diagrama de
diseño anterior se conserva como
[`diagrama_relacional_historico_14_tablas.png`](../docs/modelo-datos/diagrama_relacional_historico_14_tablas.png).
El DOCX de diseño de Fase 2 también se conserva como referencia histórica.

> El modelo histórico de diseño tenía 14 tablas; el esquema actual desplegado por Docker
> tiene **15 tablas**. Se conservan ambos para distinguir diseño original de implementación.

## 1. Entidades del esquema real

| Tabla | Columnas clave | Función |
|---|---|---|
| `sesion` | `id_sesion`, `creada_en` | Sesión anónima del visitante |
| `escaneos` | `id`, `fecha`, `materiales_detectados`, `total_objetos`, `id_sesion`, `cant_carton`, `cant_aluminio`, `cant_plastico` | Registro de escaneos aceptados |
| `inferencia` | `id_inferencia`, `id_sesion`, `id_material`, `resultado`, `confianza`, `latencia_ms`, `fecha_hora` | Resultado de inferencia por material |
| `material` | `id_material`, `nombre`, `id_contenedor` | Catálogo de materiales |
| `contenedor` | `id_contenedor`, `nombre`, `color` | Contenedor asociado al material |
| `instruccion` | `id_instruccion`, `id_material`, `tipo` | Instrucciones de reciclaje/reutilización |
| `paso_instruccion` | `id_paso`, `id_instruccion`, `orden`, `texto` | Pasos ordenados de una instrucción |
| `recurso_externo` | `id_recurso`, `id_instruccion`, `nombre`, `url` | Enlaces de apoyo |
| `comuna` | `id_comuna`, `nombre` | Comunas de la RM |
| `punto_limpio` | `id_punto`, `id_comuna`, `nombre`, `direccion`, `horario`, `lat`, `lon`, `fuente`, `coords_aproximadas` | Puntos limpios del mapa |
| `punto_material` | `id_punto`, `id_material` | Materiales aceptados por punto |
| `item_simulador` | `id_item`, `nombre`, `agua_litros`, `co2_kg`, `residuos_kg` | Factores de impacto |
| `banner_impacto` | `id_banner`, `titulo`, `texto` | Textos de la galería del simulador |
| `habito` | `id_habito`, `titulo`, `descripcion` | Catálogo de hábitos |
| `habito_cumplido` | `id_sesion`, `id_habito`, `marcado` | Relación sesión-hábito |

## 2. Relaciones lógicas

Las relaciones se infieren de las columnas compartidas; el SQL no declara todas como
restricciones `FOREIGN KEY`, por eso se documentan como relaciones lógicas.

| Relación | Cardinalidad | Columna |
|---|---|---|
| `sesion` → `escaneos` | 1:N | `escaneos.id_sesion` |
| `sesion` → `inferencia` | 1:N | `inferencia.id_sesion` |
| `sesion` → `habito_cumplido` | 1:N | `habito_cumplido.id_sesion` |
| `habito` → `habito_cumplido` | 1:N | `habito_cumplido.id_habito` |
| `material` → `inferencia` | 1:N | `inferencia.id_material` |
| `material` → `instruccion` | 1:N | `instruccion.id_material` |
| `material` → `punto_material` | 1:N | `punto_material.id_material` |
| `contenedor` → `material` | 1:N | `material.id_contenedor` |
| `instruccion` → `paso_instruccion` | 1:N | `paso_instruccion.id_instruccion` |
| `instruccion` → `recurso_externo` | 1:N | `recurso_externo.id_instruccion` |
| `comuna` → `punto_limpio` | 1:N | `punto_limpio.id_comuna` |
| `punto_limpio` → `punto_material` | 1:N | `punto_material.id_punto` |

`item_simulador` se usa desde `GET /db/impacto` como tabla de factores; no tiene FK hacia
`escaneos`. Los mapeos son `1 = plástico`, `2 = aluminio`, `3 = cartón`, distintos del
`id_material` usado por `main.py` (`1 = Cartón`, `2 = Plástico`, `3 = Aluminio`). No mezclarlos.
Ver [`DOCUMENTACION_GENERAL.md`](../docs/DOCUMENTACION_GENERAL.md) §6.

## 3. Datos sembrados

- 48 escaneos históricos.
- 3 ítems del simulador.
- 4 materiales de catálogo.
- 35 puntos limpios: 10 propios y 25 externos con coordenada aproximada y procedencia
  visible. Los 25 externos siguen pendientes de validación (`REC-155`, `REC-156`).

## 4. Diagrama ER del esquema desplegado

![Diagrama entidad-relación vigente de EcoLearn, 15 tablas](../docs/modelo-datos/diagrama_relacional.png)

```mermaid
erDiagram
    SESION ||--o{ ESCANEOS : "id_sesion"
    SESION ||--o{ INFERENCIA : "id_sesion"
    SESION ||--o{ HABITO_CUMPLIDO : "id_sesion"
    HABITO ||--o{ HABITO_CUMPLIDO : "id_habito"
    MATERIAL ||--o{ INFERENCIA : "id_material"
    MATERIAL ||--o{ INSTRUCCION : "id_material"
    MATERIAL ||--o{ PUNTO_MATERIAL : "id_material"
    CONTENEDOR ||--o{ MATERIAL : "id_contenedor"
    INSTRUCCION ||--o{ PASO_INSTRUCCION : "id_instruccion"
    INSTRUCCION ||--o{ RECURSO_EXTERNO : "id_instruccion"
    COMUNA ||--o{ PUNTO_LIMPIO : "id_comuna"
    PUNTO_LIMPIO ||--o{ PUNTO_MATERIAL : "id_punto"
```

> Las mayúsculas en el diagrama son una convención de notación; los nombres reales de las
> tablas están en minúsculas en la sección 1. `item_simulador` y `banner_impacto` son
> tablas independientes. El simulador aplica factores a los conteos desde la lógica de la
> API; no existe una relación ni una FK entre `item_simulador` y `escaneos`.

Las relaciones dibujadas con línea continua corresponden a claves foráneas declaradas en
SQL. La relación `sesion`–`escaneos` se dibuja discontinua porque `escaneos.id_sesion` se
usa como vínculo lógico de la aplicación, pero no declara una FK en el esquema.
