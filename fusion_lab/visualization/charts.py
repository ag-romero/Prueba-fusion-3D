"""Constructores de gráficos a partir de resultados del dominio."""

from __future__ import annotations

import plotly.graph_objects as go

from fusion_lab.domain.results import SimulationResult


def build_thermal_chart(result: SimulationResult) -> go.Figure:
    """Construye el gráfico temporal del índice térmico."""
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=result.time,
            y=result.thermal_index,
            mode="lines",
            name="Índice térmico",
            line={"width": 3, "color": "#e69a3a"},
        )
    )
    figure.update_layout(
        height=300,
        xaxis_title="Tiempo del modelo (unidades arbitrarias)",
        yaxis_title="Índice normalizado",
        margin={"l": 12, "r": 12, "t": 10, "b": 10},
        legend={"orientation": "h", "y": 1.12},
        hovermode="x unified",
    )
    return figure


def build_energy_chart(result: SimulationResult) -> go.Figure:
    """Construye el gráfico de términos del balance energético conceptual."""
    figure = go.Figure()
    series = (
        (result.external_heating, "Calentamiento externo"),
        (result.fusion_power_index, "Aporte de fusión modelado"),
        (result.transport_loss_index, "Pérdidas de transporte"),
        (result.radiation_loss_index, "Pérdidas radiativas"),
    )
    for values, name in series:
        figure.add_trace(
            go.Scatter(x=result.time, y=values, mode="lines", name=name)
        )
    figure.update_layout(
        height=300,
        xaxis_title="Tiempo del modelo (unidades arbitrarias)",
        yaxis_title="Índice de potencia normalizado",
        margin={"l": 12, "r": 12, "t": 10, "b": 10},
        legend={"orientation": "h", "y": 1.15},
        hovermode="x unified",
    )
    return figure
