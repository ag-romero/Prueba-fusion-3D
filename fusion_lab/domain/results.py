"""Tipo de resultado devuelto por el modelo educativo."""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


@dataclass(frozen=True, slots=True)
class SimulationResult:
    """Series temporales normalizadas que consume la capa de presentación."""

    time: FloatArray
    thermal_index: FloatArray
    external_heating: FloatArray
    fusion_power_index: FloatArray
    transport_loss_index: FloatArray
    radiation_loss_index: FloatArray
    total_loss_index: FloatArray
