"""Modelo y tipos del dominio científico-educativo."""

from fusion_lab.domain.parameters import SimulationParameters
from fusion_lab.domain.results import SimulationResult
from fusion_lab.domain.simulation import simulate

__all__ = ["SimulationParameters", "SimulationResult", "simulate"]
