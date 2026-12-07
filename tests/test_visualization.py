"""Pruebas de estructura para las figuras Plotly."""

from __future__ import annotations

from fusion_lab.domain.parameters import SimulationParameters
from fusion_lab.domain.simulation import simulate
from fusion_lab.visualization.charts import (
    build_energy_chart,
    build_thermal_chart,
)
from fusion_lab.visualization.tokamak import build_tokamak_figure


def test_tokamak_figure_contains_expected_visual_layers() -> None:
    figure = build_tokamak_figure()

    assert len(figure.data) == 19
    assert figure.data[0].type == "surface"
    assert figure.data[1].type == "surface"
    assert all(trace.type == "scatter3d" for trace in figure.data[2:])
    assert all(type(trace.showlegend) is bool for trace in figure.data[2:])


def test_thermal_chart_uses_simulation_time_and_thermal_series() -> None:
    result = simulate(SimulationParameters())
    figure = build_thermal_chart(result)

    assert len(figure.data) == 1
    assert list(figure.data[0].x) == list(result.time)
    assert list(figure.data[0].y) == list(result.thermal_index)


def test_energy_chart_contains_all_four_balance_series() -> None:
    result = simulate(SimulationParameters())
    figure = build_energy_chart(result)

    assert len(figure.data) == 4
    assert [trace.name for trace in figure.data] == [
        "Calentamiento externo",
        "Aporte de fusión modelado",
        "Pérdidas de transporte",
        "Pérdidas radiativas",
    ]
