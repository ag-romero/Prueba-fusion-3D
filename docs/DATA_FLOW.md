# Flujo de datos

## Recorrido principal

```text
Persona usuaria
      |
      v
fusion_lab.ui.controls.render_controls()
      |
      v
SimulationParameters
      |
      v
fusion_lab.domain.simulation.simulate(...)
      |
      v
SimulationResult
   /       |        \
  v        v         v
Métricas  Gráfico   Gráfico
(ui)    térmico    balance
         (Plotly)   (Plotly)

app.py también solicita la figura 3D conceptual y las secciones explicativas.
```

## Contratos entre capas

1. **Controles → dominio:** la interfaz crea `SimulationParameters`. La validación de rangos está centralizada en esa dataclass, no duplicada en cada widget.
2. **Dominio → presentación:** `simulate` devuelve `SimulationResult`. Los consumidores leen las series; no vuelven a calcular el balance.
3. **Resultado → métricas/gráficos:** cada componente recibe los datos que necesita y devuelve una salida visual.
4. **Orquestación:** `app.py` conecta las piezas y decide el orden en que se presentan. No contiene las ecuaciones ni la geometría detallada.

## Reglas para evitar mezclas

- No importar `streamlit` desde `fusion_lab/domain/`.
- No importar `streamlit` desde `fusion_lab/visualization/`.
- No duplicar cálculos de modelo en los gráficos o métricas.
- Si cambia el contrato de `SimulationParameters` o `SimulationResult`, buscar y actualizar todos sus consumidores y las pruebas.
- Al añadir una flecha nueva entre capas, justificarla y revisar que no cree dependencias circulares.
