from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from simulation import simulate

st.set_page_config(
    page_title="Laboratorio virtual de fusión",
    page_icon="⚛️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
.block-container {padding-top: 1rem; padding-bottom: 2rem; max-width: 100%; padding-left: 1rem; padding-right: 1rem;}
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
""", unsafe_allow_html=True)
st.title("⚛️ Laboratorio virtual de fusión")
st.caption("Modelo educativo interactivo · balance energético conceptual de un plasma")

with st.expander("⚙️ Ajustar parámetros del modelo", expanded=False):
    st.header("Parámetros del modelo")
    heating = st.slider(
        "Aporte de calentamiento (índice)", 0.0, 1.5, 0.65, 0.05,
        help="Intensidad relativa de calentamiento externo. No representa MW ni un ajuste operativo real.",
    )
    confinement = st.slider(
        "Confinamiento (índice)", 0.5, 3.0, 1.5, 0.1,
        help="En este modelo conceptual, un índice mayor representa menores pérdidas de transporte.",
    )
    density = st.slider(
        "Densidad de combustible (índice)", 0.5, 1.5, 1.0, 0.05,
        help="Variable relativa sin correspondencia con densidades físicas reales.",
    )
    duration = st.slider("Duración representada (unidades de tiempo)", 20, 120, 60, 5)

result = simulate(
    heating_index=heating,
    confinement_index=confinement,
    fuel_density_index=density,
    duration=float(duration),
)

last_thermal = float(result.thermal_index[-1])
last_fusion = float(result.fusion_power_index[-1])
last_losses = float(result.total_loss_index[-1])
ratio = last_fusion / heating if heating > 1e-9 else None

st.info(
    "**Alcance:** es un modelo didáctico de balance energético con variables normalizadas. "
    "No reproduce ITER ni una central real, no usa parámetros operativos reales y no sirve "
    "para diseñar, controlar o predecir el comportamiento de un reactor."
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Índice térmico final", f"{last_thermal:.2f}")
k2.metric("Generación de fusión", f"{last_fusion:.2f} u.n.")
k3.metric("Pérdidas totales", f"{last_losses:.2f} u.n.")
k4.metric("Relación ilustrativa", "—" if ratio is None else f"{ratio:.2f}", help="Generación modelada / calentamiento externo. No es el Q científico de un dispositivo real.")

left, right = st.columns([1.05, 1.35])
with left:
    st.subheader("Reactor tokamak en 3D")
    # Geometría conceptual interactiva: cámara, plasma, bobinas y líneas de campo.
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, 2 * np.pi, 44)
    U, V = np.meshgrid(u, v)

    def torus_surface(major_r: float, minor_r: float):
        X = (major_r + minor_r * np.cos(V)) * np.cos(U)
        Y = (major_r + minor_r * np.cos(V)) * np.sin(U)
        Z = minor_r * np.sin(V)
        return X, Y, Z

    fig3d = go.Figure()
    # Outer vacuum vessel (transparent shell)
    X, Y, Z = torus_surface(3.0, 1.05)
    fig3d.add_trace(go.Surface(
        x=X, y=Y, z=Z, name="Cámara", opacity=0.19,
        colorscale=[[0, "#47748e"], [1, "#8ab6c9"]],
        showscale=False, hovertemplate="Cámara de vacío<extra></extra>",
    ))
    # Plasma ring
    Xp, Yp, Zp = torus_surface(3.0, 0.48)
    fig3d.add_trace(go.Surface(
        x=Xp, y=Yp, z=Zp, name="Plasma", opacity=0.88,
        colorscale=[[0, "#d65b39"], [0.48, "#f1a34a"], [1, "#ffe49a"]],
        showscale=False, hovertemplate="Plasma (representación conceptual)<extra></extra>",
    ))
    # Toroidal field coils, represented as evenly spaced circular rings.
    coil_angles = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    a = np.linspace(0, 2 * np.pi, 90)
    for j, angle in enumerate(coil_angles):
        radius = 3.0
        cx, cy = radius * np.cos(angle), radius * np.sin(angle)
        # Coil ring lies approximately in a radial-vertical plane.
        rr = 1.34
        xc = cx + rr * np.cos(a) * np.cos(angle)
        yc = cy + rr * np.cos(a) * np.sin(angle)
        zc = rr * np.sin(a)
        fig3d.add_trace(go.Scatter3d(
            x=xc, y=yc, z=zc, mode="lines", name="Bobinas magnéticas" if j == 0 else None,
            legendgroup="coils", showlegend=(j == 0),
            line=dict(color="#5c9bc5", width=5), hoverinfo="skip",
        ))
    # Helical-looking field guide curves, illustrative only.
    for phase in np.linspace(0, 2 * np.pi, 5, endpoint=False):
        uu = np.linspace(0, 4 * np.pi, 500)
        minor = 0.59
        vv = 3.0 * uu + phase
        xm = (3.0 + minor * np.cos(vv)) * np.cos(uu)
        ym = (3.0 + minor * np.cos(vv)) * np.sin(uu)
        zm = minor * np.sin(vv)
        fig3d.add_trace(go.Scatter3d(
            x=xm, y=ym, z=zm, mode="lines", name="Líneas de campo (esquema)" if phase == 0 else None,
            legendgroup="field", showlegend=bool(phase == 0),
            line=dict(color="#69c9b0", width=2, dash="dash"), hoverinfo="skip",
        ))
    fig3d.update_layout(
        height=390,
        margin=dict(l=0, r=0, t=8, b=0),
        scene=dict(
            xaxis=dict(visible=False), yaxis=dict(visible=False), zaxis=dict(visible=False),
            aspectmode="data",
            camera=dict(eye=dict(x=1.55, y=1.55, z=1.05)),
            bgcolor="rgba(0,0,0,0)",
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", y=0.02),
    )
    st.plotly_chart(fig3d, use_container_width=True, config={"displaylogo": False, "scrollZoom": True})
    st.caption("En celular: arrastrá con un dedo para rotar y pellizcá para acercar o alejar. Geometría conceptual, no a escala ni apta para ingeniería.")

with right:
    st.subheader("Evolución del plasma")
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=result.time, y=result.thermal_index, mode="lines",
        name="Índice térmico", line=dict(width=3, color="#e69a3a"),
    ))
    fig.update_layout(
        height=300,
        xaxis_title="Tiempo del modelo (unidades arbitrarias)",
        yaxis_title="Índice normalizado",
        margin=dict(l=12, r=12, t=10, b=10),
        legend=dict(orientation="h", y=1.12),
        hovermode="x unified",
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Balance energético conceptual")
power_fig = go.Figure()
power_fig.add_trace(go.Scatter(x=result.time, y=result.external_heating, mode="lines", name="Calentamiento externo"))
power_fig.add_trace(go.Scatter(x=result.time, y=result.fusion_power_index, mode="lines", name="Aporte de fusión modelado"))
power_fig.add_trace(go.Scatter(x=result.time, y=result.transport_loss_index, mode="lines", name="Pérdidas de transporte"))
power_fig.add_trace(go.Scatter(x=result.time, y=result.radiation_loss_index, mode="lines", name="Pérdidas radiativas"))
power_fig.update_layout(
    height=300,
    xaxis_title="Tiempo del modelo (unidades arbitrarias)",
    yaxis_title="Índice de potencia normalizado",
    margin=dict(l=12, r=12, t=10, b=10),
    legend=dict(orientation="h", y=1.15),
    hovermode="x unified",
)
st.plotly_chart(power_fig, use_container_width=True)

st.subheader("¿Qué reacción se estudia?")
rxn1, rxn2, rxn3 = st.columns([1, 0.5, 1])
with rxn1:
    st.markdown("### Deuterio (²H)")
    st.write("Isótopo del hidrógeno con un protón y un neutrón.")
with rxn2:
    st.markdown("## +")
    st.markdown("## →")
with rxn3:
    st.markdown("### Tritio (³H)")
    st.write("Isótopo del hidrógeno con un protón y dos neutrones.")
st.success("En la reacción de fusión D–T se producen helio-4, un neutrón y energía. La animación conceptual no representa trayectorias ni probabilidades reales de partículas.")

with st.expander("Cómo interpretar el modelo"):
    st.markdown(
        """
        El programa integra una ecuación simplificada de balance:

        **cambio del índice térmico = calentamiento externo + fracción del aporte de fusión − pérdidas**.

        El índice de confinamiento reduce las pérdidas de transporte dentro de este ejemplo; el índice de densidad modifica el término de fusión y las pérdidas radiativas. Los coeficientes se eligieron únicamente para que el comportamiento sea estable y fácil de explorar en clase.

        **Importante:** no son coeficientes de ITER ni datos experimentales. Los valores, el tiempo y las potencias están normalizados y no equivalen a kelvin, segundos o megavatios. La relación mostrada tampoco es el factor de ganancia científica Q de un reactor real.
        """
    )

st.caption("Laboratorio educativo local · Python + Streamlit + NumPy + Plotly")
