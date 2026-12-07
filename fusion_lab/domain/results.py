"""Tipo de resultado devuelto por el modelo educativo."""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


@dataclass(frozen=True, slots=True)
class SimulationResult:
    """Series temporales normalizadas e inmutables para la capa de presentación."""

    time: FloatArray
    thermal_index: FloatArray
    external_heating: FloatArray
    fusion_power_index: FloatArray
    transport_loss_index: FloatArray
    radiation_loss_index: FloatArray
    total_loss_index: FloatArray

    def __post_init__(self) -> None:
        """Copia las series y las protege contra modificaciones posteriores."""
        for field_name in (
            "time",
            "thermal_index",
            "external_heating",
            "fusion_power_index",
            "transport_loss_index",
            "radiation_loss_index",
            "total_loss_index",
        ):
            values = np.array(
                getattr(self, field_name),
                dtype=np.float64,
                copy=True,
            )
            values.setflags(write=False)
            object.__setattr__(self, field_name, values)
