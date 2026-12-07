"""Tipo de resultado devuelto por el modelo educativo."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]

_RESULT_FIELDS = (
    "time",
    "thermal_index",
    "external_heating",
    "fusion_power_index",
    "transport_loss_index",
    "radiation_loss_index",
    "total_loss_index",
)


@dataclass(frozen=True, slots=True)
class SimulationResult:
    """Series temporales finitas, consistentes y realmente inmutables."""

    time: FloatArray
    thermal_index: FloatArray
    external_heating: FloatArray
    fusion_power_index: FloatArray
    transport_loss_index: FloatArray
    radiation_loss_index: FloatArray
    total_loss_index: FloatArray

    def __post_init__(self) -> None:
        """Valida y almacena cada serie sobre un búfer de bytes inmutable."""
        normalized: dict[str, FloatArray] = {}

        for field_name in _RESULT_FIELDS:
            raw_values = np.asarray(getattr(self, field_name))
            if raw_values.ndim != 1:
                raise ValueError(f"{field_name} debe ser una serie unidimensional.")
            if np.issubdtype(raw_values.dtype, np.bool_):
                raise TypeError(f"{field_name} no admite valores booleanos.")

            values = np.asarray(raw_values, dtype=np.float64)
            if not np.isfinite(values).all():
                raise ValueError(f"{field_name} solo puede contener valores finitos.")

            # Un búfer respaldado por bytes no permite reactivar WRITEABLE.
            immutable_values = np.frombuffer(values.tobytes(), dtype=np.float64)
            normalized[field_name] = immutable_values

        expected_length = len(normalized["time"])
        if expected_length < 2:
            raise ValueError("Las series deben contener al menos dos muestras.")

        for field_name, values in normalized.items():
            if len(values) != expected_length:
                raise ValueError(
                    f"{field_name} debe tener la misma longitud que time."
                )

        if not np.all(np.diff(normalized["time"]) > 0.0):
            raise ValueError("time debe ser estrictamente creciente.")

        for field_name, values in normalized.items():
            object.__setattr__(self, field_name, values)
