"""Modelo educativo de balance energético, separado de Streamlit y Plotly."""

from __future__ import annotations

import numpy as np

from fusion_lab.domain.parameters import SimulationParameters
from fusion_lab.domain.results import SimulationResult

# Coeficientes ilustrativos y adimensionales: no son datos experimentales.
_THERMAL_CAPACITY_INDEX = 1.2
_FUSION_SELF_HEATING_FRACTION = 0.22
_FUSION_RESPONSE_COEFFICIENT = 0.90
_RADIATION_LOSS_COEFFICIENT = 0.08


def _power_terms(
    thermal_state: float,
    confinement_index: float,
    fuel_density_index: float,
) -> tuple[float, float, float]:
    """Calcula términos ilustrativos de fusión, transporte y radiación."""
    fusion = _FUSION_RESPONSE_COEFFICIENT * fuel_density_index**2 * (
        thermal_state**2 / (0.50 + thermal_state**2)
    )
    transport = thermal_state / confinement_index
    radiation = (
        _RADIATION_LOSS_COEFFICIENT
        * fuel_density_index
        * np.sqrt(thermal_state)
    )
    return float(fusion), float(transport), float(radiation)


def simulate(parameters: SimulationParameters) -> SimulationResult:
    """Ejecuta el modelo de Euler con parámetros validados.

    La salida es una demostración conceptual normalizada. No es un modelo de
    ingeniería, no reproduce ITER y no predice el comportamiento de un reactor.
    """
    # dt se interpreta como paso máximo; se ajusta el paso efectivo para que
    # el último punto coincida exactamente con la duración solicitada.
    intervals = int(np.ceil(parameters.duration / parameters.dt))
    steps = intervals + 1
    time = np.linspace(0.0, parameters.duration, steps, dtype=np.float64)
    effective_dt = float(time[1] - time[0])

    thermal = np.zeros(steps, dtype=np.float64)
    external_heating = np.full(
        steps, parameters.heating_index, dtype=np.float64
    )
    fusion = np.zeros(steps, dtype=np.float64)
    transport = np.zeros(steps, dtype=np.float64)
    radiation = np.zeros(steps, dtype=np.float64)
    total_loss = np.zeros(steps, dtype=np.float64)

    for index in range(steps - 1):
        state = max(float(thermal[index]), 0.0)
        fusion[index], transport[index], radiation[index] = _power_terms(
            state,
            parameters.confinement_index,
            parameters.fuel_density_index,
        )
        total_loss[index] = transport[index] + radiation[index]

        net_input = (
            parameters.heating_index
            + _FUSION_SELF_HEATING_FRACTION * fusion[index]
            - total_loss[index]
        )
        # Integración explícita de Euler y suelo no negativo, para fines didácticos.
        thermal[index + 1] = max(
            0.0,
            state + (net_input / _THERMAL_CAPACITY_INDEX) * effective_dt,
        )

    fusion[-1], transport[-1], radiation[-1] = _power_terms(
        max(float(thermal[-1]), 0.0),
        parameters.confinement_index,
        parameters.fuel_density_index,
    )
    total_loss[-1] = transport[-1] + radiation[-1]

    return SimulationResult(
        time=time,
        thermal_index=thermal,
        external_heating=external_heating,
        fusion_power_index=fusion,
        transport_loss_index=transport,
        radiation_loss_index=radiation,
        total_loss_index=total_loss,
    )
