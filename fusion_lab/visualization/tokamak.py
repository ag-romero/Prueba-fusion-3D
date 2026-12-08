"""Geometría 3D conceptual del tokamak."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go


def _torus_surface(
    major_radius: float,
    minor_radius: float,
    u: np.ndarray,
    v: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Devuelve una superficie toroidal para visualización esquemática."""
    x = (major_radius + minor_radius * np.cos(v)) * np.cos(u)
    y = (major_radius + minor_radius * np.cos(v)) * np.sin(u)
    z = minor_radius * np.sin(v)
    return x, y, z


def build_tokamak_figure() -> go.Figure:
    """Construye la figura 3D conceptual de cámara, plasma y bobinas."""
    u_axis = np.linspace(0.0, 2.0 * np.pi, 100)
    v_axis = np.linspace(0.0, 2.0 * np.pi, 44)
    u_grid, v_grid = np.meshgrid(u_axis, v_axis)

    figure = go.Figure()
    x, y, z = _torus_surface(3.0, 1.05, u_grid, v_grid)
    figure.add_trace(
        go.Surface(
            x=x,
            y=y,
            z=z,
            name="Cámara",
            opacity=0.19,
            colorscale=[[0, "#47748e"], [1, "#8ab6c9"]],
            showscale=False,
            hovertemplate="Cámara de vacío<extra></extra>",
        )
    )

    x_plasma, y_plasma, z_plasma = _torus_surface(
        3.0, 0.48, u_grid, v_grid
    )
    figure.add_trace(
        go.Surface(
            x=x_plasma,
            y=y_plasma,
            z=z_plasma,
            name="Plasma",
            opacity=0.88,
            colorscale=[
                [0, "#d65b39"],
                [0.48, "#f1a34a"],
                [1, "#ffe49a"],
            ],
            showscale=False,
            hovertemplate="Plasma (representación conceptual)<extra></extra>",
        )
    )

    coil_angles = np.linspace(0.0, 2.0 * np.pi, 12, endpoint=False)
    coil_parameter = np.linspace(0.0, 2.0 * np.pi, 90)
    for index, angle in enumerate(coil_angles):
        radius = 3.0
        center_x = radius * np.cos(angle)
        center_y = radius * np.sin(angle)
        coil_radius = 1.34
        x_coil = center_x + coil_radius * np.cos(coil_parameter) * np.cos(angle)
        y_coil = center_y + coil_radius * np.cos(coil_parameter) * np.sin(angle)
        z_coil = coil_radius * np.sin(coil_parameter)
        figure.add_trace(
            go.Scatter3d(
                x=x_coil,
                y=y_coil,
                z=z_coil,
                mode="lines",
                name="Bobinas magnéticas" if index == 0 else None,
                legendgroup="coils",
                showlegend=bool(index == 0),
                line={"color": "#5c9bc5", "width": 5},
                hoverinfo="skip",
            )
        )

    for index, phase in enumerate(np.linspace(0.0, 2.0 * np.pi, 5, endpoint=False)):
        toroidal_angle = np.linspace(0.0, 4.0 * np.pi, 500)
        minor_radius = 0.59
        poloidal_angle = 3.0 * toroidal_angle + phase
        x_field = (3.0 + minor_radius * np.cos(poloidal_angle)) * np.cos(
            toroidal_angle
        )
        y_field = (3.0 + minor_radius * np.cos(poloidal_angle)) * np.sin(
            toroidal_angle
        )
        z_field = minor_radius * np.sin(poloidal_angle)
        figure.add_trace(
            go.Scatter3d(
                x=x_field,
                y=y_field,
                z=z_field,
                mode="lines",
                name="Líneas de campo (esquema)" if index == 0 else None,
                legendgroup="field",
                showlegend=bool(index == 0),
                line={"color": "#69a99b", "width": 2, "dash": "dash"},
                hoverinfo="skip",
            )
        )

    figure.update_layout(
        template="plotly_dark",
        height=390,
        margin={"l": 0, "r": 0, "t": 8, "b": 0},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#d5deea"},
        scene={
            "xaxis": {"visible": False},
            "yaxis": {"visible": False},
            "zaxis": {"visible": False},
            "aspectmode": "data",
            "camera": {"eye": {"x": 1.55, "y": 1.55, "z": 1.05}},
            "bgcolor": "rgba(0,0,0,0)",
        },
        legend={
            "orientation": "h",
            "y": 0.02,
            "font": {"color": "#c5d1df"},
        },
    )
    return figure
