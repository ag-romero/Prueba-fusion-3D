"""Punto de entrada de la aplicación Streamlit."""

from __future__ import annotations

import streamlit as st

from fusion_lab.domain.simulation import simulate
from fusion_lab.ui.controls import render_controls
from fusion_lab.ui.dashboard import render_metrics
from fusion_lab.ui.sections import (
    render_model_explanation,
    render_reaction_section,
    render_scope_notice,
)
from fusion_lab.ui.theme import apply_mobile_styles
from fusion_lab.visualization.charts import (
    build_energy_chart,
    build_thermal_chart,
)
from fusion_lab.visualization.tokamak import build_tokamak_figure


def main() -> None:
    """Construye la página y conecta interfaz, modelo y visualizaciones."""
    st.set_page_config(
        page_title="Laboratorio virtual de fusión",
        page_icon="⚛️",
        layout="centered",
        initial_sidebar_state="collapsed",
    )
    apply_mobile_styles()

    st.title("⚛️ Laboratorio virtual de fusión")
    st.caption(
        "Modelo educativo interactivo · balance energético conceptual de un plasma"
    )

    parameters = render_controls()
    result = simulate(parameters)

    render_scope_notice()
    render_metrics(result, parameters)

    left, right = st.columns([1.05, 1.35])
    with left:
        st.subheader("Reactor tokamak en 3D")
        st.plotly_chart(
            build_tokamak_figure(),
            use_container_width=True,
            config={"displaylogo": False, "scrollZoom": True},
        )
        st.caption(
            "En celular: arrastrá con un dedo para rotar y pellizcá para acercar "
            "o alejar. Geometría conceptual, no a escala ni apta para ingeniería."
        )

    with right:
        st.subheader("Evolución del plasma")
        st.plotly_chart(
            build_thermal_chart(result),
            use_container_width=True,
        )

    st.subheader("Balance energético conceptual")
    st.plotly_chart(
        build_energy_chart(result),
        use_container_width=True,
    )

    render_reaction_section()
    render_model_explanation()
    st.caption("Laboratorio educativo · Python + Streamlit + NumPy + Plotly")


if __name__ == "__main__":
    main()
