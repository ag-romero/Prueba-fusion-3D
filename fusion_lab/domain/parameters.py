"""Parámetros de entrada validados para el modelo didáctico."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True, slots=True)
class SimulationParameters:
    """Parámetros normalizados; ninguno representa una unidad de ingeniería real."""

    heating_index: float = 0.65
    confinement_index: float = 1.5
    fuel_density_index: float = 1.0
    duration: float = 60.0
    dt: float = 0.05

    def __post_init__(self) -> None:
        """Rechaza entradas no finitas o fuera del rango didáctico definido."""
        ranges = {
            "heating_index": (self.heating_index, 0.0, 1.5),
            "confinement_index": (self.confinement_index, 0.5, 3.0),
            "fuel_density_index": (self.fuel_density_index, 0.5, 1.5),
            "duration": (self.duration, 1.0, 120.0),
            "dt": (self.dt, 0.005, 0.1),
        }
        for name, (value, minimum, maximum) in ranges.items():
            try:
                finite = math.isfinite(value)
            except TypeError as exc:
                raise TypeError(f"{name} debe ser numérico") from exc
            if not finite:
                raise ValueError(f"{name} debe ser un número finito")
            if not minimum <= value <= maximum:
                raise ValueError(
                    f"{name} debe estar entre {minimum} y {maximum}"
                )
