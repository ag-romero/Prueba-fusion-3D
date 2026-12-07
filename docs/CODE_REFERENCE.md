# Referencia de código

Este documento cataloga las interfaces públicas y los parámetros relevantes. No es una transcripción línea por línea del programa. Para confirmar el comportamiento, inspeccionar siempre la implementación actual y ejecutar las pruebas aplicables.

## Entrada de la aplicación

### `app.py`

- `main() -> None`: configura Streamlit, obtiene parámetros, ejecuta el modelo y solicita las figuras y secciones de interfaz.
- Es el punto de entrada: `streamlit run app.py`.

## Dominio

### `fusion_lab.domain.parameters.SimulationParameters`

Dataclass inmutable con los parámetros normalizados que recibe el modelo.

| Campo | Valor predeterminado | Rango permitido | Significado didáctico |
|---|---:|---:|---|
| `heating_index` | `0.65` | 0.0–1.5 | Índice relativo de calentamiento externo |
| `confinement_index` | `1.5` | 0.5–3.0 | Índice que modifica las pérdidas de transporte |
| `fuel_density_index` | `1.0` | 0.5–1.5 | Índice relativo asociado al combustible |
| `duration` | `60.0` | 1.0–120.0 | Duración del tiempo representado, arbitraria |
| `dt` | `0.05` | 0.005–0.1 | Paso temporal máximo solicitado, arbitrario; el paso efectivo se ajusta para cubrir exactamente `duration` |

La clase acepta valores escalares reales finitos dentro de los rangos definidos. Rechaza explícitamente booleanos y entradas no escalares. El integrador trata `dt` como paso máximo y calcula un paso efectivo compatible con la duración total. Estos valores no son unidades físicas ni consignas de operación.

### `fusion_lab.domain.results.SimulationResult`

Dataclass que transporta las series temporales:

- `time`: eje temporal normalizado.
- `thermal_index`: índice térmico del modelo.
- `external_heating`: aporte externo constante.
- `fusion_power_index`: término de aporte de fusión ilustrativo.
- `transport_loss_index`: pérdidas de transporte ilustrativas.
- `radiation_loss_index`: pérdidas radiativas ilustrativas.
- `total_loss_index`: suma de pérdidas de transporte y radiativas.

Todas las series son arreglos NumPy de valores `float64`. Al construir el resultado, cada serie se copia y se marca como solo lectura; modificar el arreglo de origen o intentar escribir en el resultado no altera sus datos.

### `fusion_lab.domain.simulation.simulate(parameters) -> SimulationResult`

Ejecuta el balance educativo mediante integración explícita de Euler. Recibe `SimulationParameters` y devuelve las series del modelo. No importa Streamlit ni Plotly.

Constantes privadas del modelo:

| Nombre | Valor inicial | Uso |
|---|---:|---|
| `_THERMAL_CAPACITY_INDEX` | 1.2 | Escala ilustrativa del cambio del índice térmico |
| `_FUSION_SELF_HEATING_FRACTION` | 0.22 | Fracción ilustrativa del aporte de fusión que realimenta el balance |
| `_FUSION_RESPONSE_COEFFICIENT` | 0.90 | Escala del término de fusión didáctico |
| `_RADIATION_LOSS_COEFFICIENT` | 0.08 | Escala del término radiativo didáctico |

`_power_terms(...)` es una función auxiliar privada que devuelve los términos de fusión, transporte y radiación para un estado dado. Los coeficientes no son datos experimentales.

## Visualización

### `fusion_lab.visualization.tokamak.build_tokamak_figure() -> plotly.graph_objects.Figure`

Construye cámara, plasma, bobinas y curvas ilustrativas. La geometría es esquemática y no calcula un campo magnético físico.

### `fusion_lab.visualization.charts`

- `build_thermal_chart(result)`: figura del índice térmico respecto del tiempo.
- `build_energy_chart(result)`: figura de calentamiento, aporte de fusión modelado y pérdidas.

Ambas funciones reciben `SimulationResult` y devuelven una figura Plotly.

## Interfaz

### `fusion_lab.ui.controls.render_controls() -> SimulationParameters`

Muestra los sliders y convierte sus valores en parámetros validados.

### `fusion_lab.ui.dashboard.render_metrics(result, parameters) -> None`

Muestra cuatro indicadores derivados de las series finales.

### `fusion_lab.ui.sections`

- `render_scope_notice()`: comunica el alcance y las limitaciones.
- `render_reaction_section()`: explica de forma general la reacción D–T.
- `render_model_explanation()`: muestra la descripción conceptual del balance.

### `fusion_lab.ui.theme.apply_mobile_styles() -> None`

Aplica ajustes CSS de presentación para pantallas estrechas.

## Política de cambios

Cuando se cambie el nombre, tipo, rango, valor predeterminado o significado de una interfaz o parámetro de esta lista, actualizar este documento y las pruebas relacionadas. No usar este catálogo como sustituto de inspeccionar el código vigente.
