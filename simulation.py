"""Modelo educativo, adimensional y no predictivo de balance energético de plasma."""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class SimulationResult:
    time: np.ndarray
    thermal_index: np.ndarray
    external_heating: np.ndarray
    fusion_power_index: np.ndarray
    transport_loss_index: np.ndarray
    radiation_loss_index: np.ndarray
    total_loss_index: np.ndarray


def simulate(
    heating_index: float = 0.65,
    confinement_index: float = 1.5,
    fuel_density_index: float = 1.0,
    duration: float = 60.0,
    dt: float = 0.05,
) -> SimulationResult:
    """Run a simple conceptual energy-balance model.

    All inputs and outputs are normalized teaching indices, NOT engineering units.
    The equations are intentionally illustrative and must not be used to design,
    operate, control, or predict a real fusion device.
    """
    if not 0.0 <= heating_index <= 1.5:
        raise ValueError("heating_index must be between 0 and 1.5")
    if not 0.5 <= confinement_index <= 3.0:
        raise ValueError("confinement_index must be between 0.5 and 3.0")
    if not 0.5 <= fuel_density_index <= 1.5:
        raise ValueError("fuel_density_index must be between 0.5 and 1.5")
    if not 1.0 <= duration <= 120.0:
        raise ValueError("duration must be between 1 and 120")
    if not 0.005 <= dt <= 0.1:
        raise ValueError("dt must be between 0.005 and 0.1")

    steps = int(round(duration / dt)) + 1
    time = np.linspace(0.0, duration, steps)
    thermal = np.zeros(steps, dtype=float)
    heat = np.full(steps, heating_index, dtype=float)
    fusion = np.zeros(steps, dtype=float)
    transport = np.zeros(steps, dtype=float)
    radiation = np.zeros(steps, dtype=float)
    total_loss = np.zeros(steps, dtype=float)

    # Toy coefficients: chosen for a stable, legible classroom demonstration.
    thermal_capacity = 1.2
    fusion_self_heating_fraction = 0.22

    for i in range(steps - 1):
        state = max(thermal[i], 0.0)
        # Saturating response used only to illustrate a feedback term.
        fusion[i] = 0.90 * fuel_density_index**2 * (state**2 / (0.50 + state**2))
        transport[i] = state / confinement_index
        radiation[i] = 0.08 * fuel_density_index * np.sqrt(state)
        total_loss[i] = transport[i] + radiation[i]

        net_input = (
            heating_index
            + fusion_self_heating_fraction * fusion[i]
            - total_loss[i]
        )
        # Explicit Euler integration with a non-negative state floor.
        thermal[i + 1] = max(0.0, state + (net_input / thermal_capacity) * dt)

    # Fill final time-step values for clean chart endpoints.
    state = max(thermal[-1], 0.0)
    fusion[-1] = 0.90 * fuel_density_index**2 * (state**2 / (0.50 + state**2))
    transport[-1] = state / confinement_index
    radiation[-1] = 0.08 * fuel_density_index * np.sqrt(state)
    total_loss[-1] = transport[-1] + radiation[-1]

    return SimulationResult(
        time=time,
        thermal_index=thermal,
        external_heating=heat,
        fusion_power_index=fusion,
        transport_loss_index=transport,
        radiation_loss_index=radiation,
        total_loss_index=total_loss,
    )
