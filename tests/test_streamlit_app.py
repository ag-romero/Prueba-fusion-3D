"""Prueba de humo de la aplicación completa mediante Streamlit AppTest."""

from __future__ import annotations

from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_streamlit_app_renders_without_exception() -> None:
    """La página principal debe renderizar sin excepciones de Streamlit."""
    streamlit_testing = pytest.importorskip("streamlit.testing.v1")
    app = streamlit_testing.AppTest.from_file(str(PROJECT_ROOT / "app.py"))

    app.run()

    assert not app.exception
