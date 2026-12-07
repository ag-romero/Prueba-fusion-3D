"""Pruebas de límites entre capas de la arquitectura modular."""

from __future__ import annotations

import ast
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _imported_top_level_names(source: str) -> set[str]:
    """Extrae los nombres de primer nivel importados desde un módulo Python."""
    tree = ast.parse(source)
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".", maxsplit=1)[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".", maxsplit=1)[0])
    return imported


def test_domain_and_visualization_respect_dependency_boundaries() -> None:
    """El dominio y la visualización no deben depender de la interfaz Streamlit."""
    domain_files = sorted((PROJECT_ROOT / "fusion_lab/domain").glob("*.py"))
    visualization_files = sorted(
        (PROJECT_ROOT / "fusion_lab/visualization").glob("*.py")
    )

    assert domain_files
    assert visualization_files

    for source_file in domain_files:
        imported = _imported_top_level_names(source_file.read_text(encoding="utf-8"))
        assert "streamlit" not in imported, source_file
        assert "plotly" not in imported, source_file

    for source_file in visualization_files:
        imported = _imported_top_level_names(source_file.read_text(encoding="utf-8"))
        assert "streamlit" not in imported, source_file
