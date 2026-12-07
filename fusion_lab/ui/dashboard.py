"""Indicadores resumidos del resultado de simulación."""

from __future__ import annotations

import streamlit as st

from fusion_lab.domain.parameters import SimulationParameters
from fusion_lab.domain.results import SimulationResult


def render_metrics(
    result: SimulationResult,
    parameters: SimulationParameters,
) -> None:
    """Muestra métricas finales, conservando unidades normalizadas."""
    final_thermal = float(result.thermal_index[-1])
    final_fusion = float(result.fusion_power_index[-1])
    final_losses = float(result.total_loss_index[-1])
    illustrative_ratio = (
        final_fusion / parameters.heating_index
        if parameters.heating_index > 1e-9
        else None
    )

    metric_1, metric_2, metric_3, metric_4 = st.columns(4)
    metric_1.metric("Índice térmico final", f"{final_thermal:.2f}")
    metric_2.metric("Generación de fusión", f"{final_fusion:.2f} u.n.")
    metric_3.metric("Pérdidas totales", f"{final_losses:.2f} u.n.")
    metric_4.metric(
        "Relación ilustrativa",
        "—" if illustrative_ratio is None else f"{illustrative_ratio:.2f}",
        help=(
            "Generación modelada / calentamiento externo. "
            "No es el Q científico de un dispositivo real."
        ),
    )
