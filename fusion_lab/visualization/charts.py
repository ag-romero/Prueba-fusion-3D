"""Constructores de gráficos a partir de resultados del dominio."""

from __future__ import annotations

import plotly.graph_objects as go

from fusion_lab.domain.results import SimulationResult


def _apply_chart_theme(
    figure: go.Figure,
    *,
    height: int,
    xaxis_title: str,
    yaxis_title: str,
) -> None:
    """Aplica el tema visual común sin alterar los datos de las series."""
    axis_style = {
        "gridcolor": "rgba(143, 163, 187, 0.16)",
        "linecolor": "rgba(143, 163, 187, 0.35)",
        "zerolinecolor": "rgba(143, 163, 187, 0.25)",
        "tickfont": {"color": "#b8c6d7"},
        "title_font": {"color": "#cbd6e3"},
    }
    figure.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0, 0, 0, 0)",
        plot_bgcolor="rgba(0, 0, 0, 0)",
        font={"color": "#d5deea"},
        xaxis={**axis_style, "title": xaxis_title},
        yaxis={**axis_style, "title": yaxis_title},
        margin={"l": 12, "r": 12, "t": 22, "b": 12},
        legend={
            "orientation": "h",
            "y": 1.12,
            "font": {"color": "#c5d1df"},
        },
        hovermode="x unified",
    )


def build_thermal_chart(result: SimulationResult) -> go.Figure:
    """Construye el gráfico temporal del índice térmico."""
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=result.time,
            y=result.thermal_index,
            mode="lines",
            name="Índice térmico",
            line={"width": 3, "color": "#d99a50"},
        )
    )
    _apply_chart_theme(
        figure,
        height=300,
        xaxis_title="Tiempo del modelo (unidades arbitrarias)",
        yaxis_title="Índice normalizado",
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
    _apply_chart_theme(
        figure,
        height=300,
        xaxis_title="Tiempo del modelo (unidades arbitrarias)",
        yaxis_title="Índice de potencia normalizado",
    )
    return figure
