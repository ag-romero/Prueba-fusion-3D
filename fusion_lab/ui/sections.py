"""Secciones explicativas de la interfaz."""

from __future__ import annotations

import streamlit as st


def render_scope_notice() -> None:
    """Expone las limitaciones del simulador en un lugar visible."""
    st.info(
        "**Alcance:** es un modelo didáctico de balance energético con variables "
        "normalizadas. No reproduce ITER ni una central real, no usa parámetros "
        "operativos reales y no sirve para diseñar, controlar o predecir el "
        "comportamiento de un reactor."
    )


def render_reaction_section() -> None:
    """Explica en términos generales la reacción de fusión D–T."""
    st.subheader("¿Qué reacción se estudia?")
    deuterium, symbol, tritium = st.columns([1, 0.5, 1])
    with deuterium:
        st.markdown("### Deuterio (²H)")
        st.write("Isótopo del hidrógeno con un protón y un neutrón.")
    with symbol:
        st.markdown("## +")
        st.markdown("## →")
    with tritium:
        st.markdown("### Tritio (³H)")
        st.write("Isótopo del hidrógeno con un protón y dos neutrones.")
    st.success(
        "En la reacción de fusión D–T se producen helio-4, un neutrón y energía. "
        "La representación es conceptual y no muestra trayectorias ni "
        "probabilidades reales de partículas."
    )


def render_model_explanation() -> None:
    """Explica las ecuaciones didácticas y sus límites."""
    with st.expander("Cómo interpretar el modelo"):
        st.markdown(
            """
            El programa integra una ecuación simplificada de balance:

            **cambio del índice térmico = calentamiento externo + fracción del aporte de fusión − pérdidas**.

            El índice de confinamiento reduce las pérdidas de transporte dentro
            de este ejemplo; el índice de densidad modifica el término de fusión
            y las pérdidas radiativas. Los coeficientes se eligieron únicamente
            para que el comportamiento sea estable y fácil de explorar en clase.

            **Importante:** no son coeficientes de ITER ni datos experimentales.
            Los valores, el tiempo y las potencias están normalizados y no
            equivalen a kelvin, segundos o megavatios. La relación mostrada
            tampoco es el factor de ganancia científica Q de un reactor real.
            """
        )
