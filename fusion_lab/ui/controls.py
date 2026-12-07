"""Controles de usuario y conversión a parámetros del dominio."""

from __future__ import annotations

import streamlit as st

from fusion_lab.domain.parameters import SimulationParameters


def render_controls() -> SimulationParameters:
    """Muestra controles y devuelve un conjunto validado de parámetros."""
    with st.expander("⚙️ Ajustar parámetros del modelo", expanded=False):
        st.header("Parámetros del modelo")
        heating = st.slider(
            "Aporte de calentamiento (índice)",
            0.0,
            1.5,
            0.65,
            0.05,
            help=(
                "Intensidad relativa de calentamiento externo. "
                "No representa MW ni un ajuste operativo real."
            ),
        )
        confinement = st.slider(
            "Confinamiento (índice)",
            0.5,
            3.0,
            1.5,
            0.1,
            help=(
                "En este modelo conceptual, un índice mayor representa "
                "menores pérdidas de transporte."
            ),
        )
        density = st.slider(
            "Densidad de combustible (índice)",
            0.5,
            1.5,
            1.0,
            0.05,
            help="Variable relativa sin correspondencia con densidades físicas reales.",
        )
        duration = st.slider(
            "Duración representada (unidades de tiempo)", 20, 120, 60, 5
        )

    return SimulationParameters(
        heating_index=float(heating),
        confinement_index=float(confinement),
        fuel_density_index=float(density),
        duration=float(duration),
    )
