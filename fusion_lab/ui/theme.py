"""Estilos sobrios y adaptables para la interfaz Streamlit."""

from __future__ import annotations

import streamlit as st


def apply_mobile_styles() -> None:
    """Aplica una paleta discreta y ajustes de lectura para escritorio y móvil."""
    st.markdown(
        """
        <style>
        :root {
          color-scheme: dark;
        }

        .stApp {
          background: linear-gradient(
            160deg,
            #0d1726 0%,
            #101c2c 58%,
            #0c1624 100%
          );
          color: #e4ebf4;
        }

        [data-testid="stHeader"] {
          background: rgba(13, 23, 38, 0.92);
        }

        .block-container {
          max-width: 1240px;
          /* Streamlit overlays its header on the main scroll area. Keep the
             first content block below it so the page can reach a clean top. */
          padding: 5.5rem 1.25rem 2.25rem;
        }

        [data-testid="stMain"] {
          scroll-padding-top: 5.5rem;
        }

        h1, h2, h3 {
          color: #edf2f8 !important;
          letter-spacing: -0.02em;
        }

        h1 {
          font-size: 1.9rem !important;
          font-weight: 650 !important;
          margin-bottom: 0.15rem !important;
        }

        h2 {
          font-size: 1.35rem !important;
          font-weight: 600 !important;
          padding-bottom: 0.35rem;
          border-bottom: 1px solid rgba(133, 157, 186, 0.20);
        }

        h3 {
          font-size: 1.08rem !important;
          font-weight: 600 !important;
        }

        p, label, [data-testid="stMarkdownContainer"] {
          color: #d5deea;
        }

        [data-testid="stCaptionContainer"] {
          color: #9eafc4;
        }

        [data-testid="stMetric"] {
          background: rgba(24, 39, 58, 0.72);
          border: 1px solid rgba(119, 148, 181, 0.25);
          border-radius: 10px;
          padding: 0.72rem 0.8rem;
        }

        [data-testid="stMetricLabel"] {
          color: #aebed1 !important;
        }

        [data-testid="stMetricValue"] {
          color: #f0f4f9 !important;
          font-weight: 620;
        }

        [data-testid="stExpander"] {
          border: 1px solid rgba(119, 148, 181, 0.28);
          border-radius: 10px;
          background: rgba(20, 33, 50, 0.68);
        }

        [data-testid="stAlert"] {
          border-radius: 9px;
          border-width: 1px;
        }

        [data-testid="stPlotlyChart"] {
          width: 100%;
          overflow: hidden;
          border: 1px solid rgba(119, 148, 181, 0.22);
          border-radius: 10px;
          background: rgba(16, 29, 45, 0.55);
        }

        .stButton > button {
          border-radius: 8px;
          border: 1px solid #426d9a;
          background: #214d78;
          color: #f3f6fb;
          transition: background-color 120ms ease;
        }

        .stButton > button:hover {
          border-color: #6a96c2;
          background: #2b5d8b;
          color: #ffffff;
        }

        hr {
          border-color: rgba(133, 157, 186, 0.20);
        }

        @media (max-width: 600px) {
          .block-container {
            padding: 5.5rem 0.65rem 1.5rem;
          }

          h1 {
            font-size: 1.45rem !important;
          }

          h2 {
            font-size: 1.18rem !important;
          }

          h3 {
            font-size: 1.02rem !important;
          }

          [data-testid="stMetric"] {
            padding: 0.55rem 0.6rem;
          }

          [data-testid="stMetricLabel"] {
            font-size: 0.72rem;
          }

          [data-testid="stMetricValue"] {
            font-size: 1.18rem;
          }

          [data-testid="stPlotlyChart"] {
            overflow: hidden;
          }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
