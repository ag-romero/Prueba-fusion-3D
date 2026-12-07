"""Estilos pequeños para mejorar el uso en pantallas móviles."""

from __future__ import annotations

import streamlit as st


def apply_mobile_styles() -> None:
    """Aplica ajustes visuales de ancho y tipografía para celular."""
    st.markdown(
        """
        <style>
        .block-container {padding: 1rem 1rem 2rem; max-width: 100%;}
        [data-testid="stMetric"] {padding: .65rem .7rem; border: 1px solid rgba(128,128,128,.22); border-radius: 12px;}
        [data-testid="stPlotlyChart"] {width: 100%;}
        @media (max-width: 600px) {
          .block-container {padding-left: .65rem; padding-right: .65rem;}
          h1 {font-size: 1.45rem !important;}
          h2 {font-size: 1.2rem !important;}
          h3 {font-size: 1.05rem !important;}
          [data-testid="stMetric"] label {font-size: .72rem;}
          [data-testid="stMetric"] [data-testid="stMetricValue"] {font-size: 1.25rem;}
          [data-testid="stPlotlyChart"] {overflow: hidden;}
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
