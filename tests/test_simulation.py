"""Pruebas del comportamiento observable del modelo educativo."""

from __future__ import annotations

import re

import numpy as np
import pytest

from fusion_lab import __version__
from fusion_lab.domain.parameters import SimulationParameters
from fusion_lab.domain.results import SimulationResult
from fusion_lab.domain.simulation import simulate


def _make_result(**overrides: object) -> SimulationResult:
    source = np.arange(4, dtype=np.float64)
    values: dict[str, object] = {
        "time": source,
        "thermal_index": source,
        "external_heating": source,
        "fusion_power_index": source,
        "transport_loss_index": source,
        "radiation_loss_index": source,
        "total_loss_index": source,
    }
    values.update(overrides)
    return SimulationResult(**values)


def test_default_simulation_has_expected_time_grid() -> None:
    parameters = SimulationParameters()
    result = simulate(parameters)

    assert result.time[0] == pytest.approx(0.0)
    assert result.time[-1] == pytest.approx(parameters.duration)
    assert len(result.time) == 1201


def test_all_result_series_have_same_length_and_finite_values() -> None:
    result = simulate(SimulationParameters())
    series = (
        result.thermal_index,
        result.external_heating,
        result.fusion_power_index,
        result.transport_loss_index,
        result.radiation_loss_index,
        result.total_loss_index,
    )

    assert all(len(values) == len(result.time) for values in series)
    assert all(np.isfinite(values).all() for values in series)


def test_result_arrays_are_copied_and_cannot_be_made_writeable() -> None:
    source = np.arange(4, dtype=np.float64)
    result = SimulationResult(
        time=source,
        thermal_index=source,
        external_heating=source,
        fusion_power_index=source,
        transport_loss_index=source,
        radiation_loss_index=source,
        total_loss_index=source,
    )

    source[0] = 99.0
    result_arrays = (
        result.time,
        result.thermal_index,
        result.external_heating,
        result.fusion_power_index,
        result.transport_loss_index,
        result.radiation_loss_index,
        result.total_loss_index,
    )
    for values in result_arrays:
        assert values[0] == pytest.approx(0.0)
        assert not values.flags.writeable
        with pytest.raises(ValueError):
            values[0] = 1.0
        with pytest.raises(ValueError):
            values.setflags(write=True)


@pytest.mark.parametrize(
    "field",
    [
        "time",
        "thermal_index",
        "external_heating",
        "fusion_power_index",
        "transport_loss_index",
        "radiation_loss_index",
        "total_loss_index",
    ],
)
def test_result_rejects_non_one_dimensional_series(field: str) -> None:
    with pytest.raises(ValueError, match="unidimensional"):
        _make_result(**{field: np.array([[0.0, 1.0]])})


@pytest.mark.parametrize(
    "field",
    [
        "thermal_index",
        "external_heating",
        "fusion_power_index",
        "transport_loss_index",
        "radiation_loss_index",
        "total_loss_index",
    ],
)
def test_result_rejects_series_with_inconsistent_lengths(field: str) -> None:
    with pytest.raises(ValueError, match="misma longitud"):
        _make_result(**{field: np.arange(3, dtype=np.float64)})


@pytest.mark.parametrize("invalid_value", [np.nan, np.inf, -np.inf])
def test_result_rejects_non_finite_values(invalid_value: float) -> None:
    with pytest.raises(ValueError, match="finitos"):
        _make_result(thermal_index=np.array([0.0, 1.0, invalid_value, 3.0]))


@pytest.mark.parametrize(
    "invalid_time",
    [
        np.array([0.0]),
        np.array([0.0, 1.0, 1.0, 2.0]),
        np.array([0.0, 2.0, 1.0, 3.0]),
    ],
)
def test_result_rejects_invalid_time_axis(invalid_time: np.ndarray) -> None:
    with pytest.raises(ValueError):
        _make_result(time=invalid_time)


def test_package_version_matches_project_metadata() -> None:
    from pathlib import Path

    project_file = Path(__file__).resolve().parents[1] / "pyproject.toml"
    project_text = project_file.read_text(encoding="utf-8")

    assert __version__ == "2.0.2"
    assert 'version = "2.0.2"' in project_text


def test_nonnegative_state_and_loss_series() -> None:
    result = simulate(SimulationParameters())

    assert (result.thermal_index >= 0.0).all()
    assert (result.fusion_power_index >= 0.0).all()
    assert (result.transport_loss_index >= 0.0).all()
    assert (result.radiation_loss_index >= 0.0).all()
    assert (result.total_loss_index >= 0.0).all()


def test_external_heating_is_constant_and_matches_input() -> None:
    parameters = SimulationParameters(heating_index=0.9)
    result = simulate(parameters)

    assert np.all(result.external_heating == pytest.approx(0.9))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("heating_index", -0.01),
        ("heating_index", 1.51),
        ("confinement_index", 0.49),
        ("confinement_index", 3.01),
        ("fuel_density_index", 0.49),
        ("fuel_density_index", 1.51),
        ("duration", 0.99),
        ("duration", 120.01),
        ("dt", 0.004),
        ("dt", 0.101),
        ("heating_index", float("nan")),
        ("duration", float("inf")),
    ],
)
def test_invalid_parameters_are_rejected(field: str, value: float) -> None:
    with pytest.raises(ValueError):
        SimulationParameters(**{field: value})


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("heating_index", True),
        ("confinement_index", np.bool_(False)),
        ("duration", "60"),
        ("dt", np.array([0.05])),
    ],
)
def test_boolean_and_non_scalar_parameters_are_rejected(
    field: str,
    value: object,
) -> None:
    with pytest.raises(TypeError):
        SimulationParameters(**{field: value})


def test_zero_heating_keeps_zero_initial_state_at_zero() -> None:
    result = simulate(SimulationParameters(heating_index=0.0))

    assert result.thermal_index[0] == pytest.approx(0.0)
    assert result.fusion_power_index[0] == pytest.approx(0.0)


def test_simulation_is_deterministic_for_same_parameters() -> None:
    parameters = SimulationParameters()
    first = simulate(parameters)
    second = simulate(parameters)

    np.testing.assert_array_equal(first.thermal_index, second.thermal_index)
    np.testing.assert_array_equal(first.fusion_power_index, second.fusion_power_index)


def test_time_grid_covers_duration_without_exceeding_requested_step() -> None:
    parameters = SimulationParameters(duration=1.0, dt=0.06)
    result = simulate(parameters)

    assert result.time[-1] == pytest.approx(1.0)
    assert np.diff(result.time).max() <= parameters.dt
    assert np.diff(result.time).max() == pytest.approx(np.diff(result.time).min())
, project_text, re.MULTILINE)

    assert version_match is not None
    assert __version__ == version_match.group(1)


def test_nonnegative_state_and_loss_series() -> None:
    result = simulate(SimulationParameters())

    assert (result.thermal_index >= 0.0).all()
    assert (result.fusion_power_index >= 0.0).all()
    assert (result.transport_loss_index >= 0.0).all()
    assert (result.radiation_loss_index >= 0.0).all()
    assert (result.total_loss_index >= 0.0).all()


def test_external_heating_is_constant_and_matches_input() -> None:
    parameters = SimulationParameters(heating_index=0.9)
    result = simulate(parameters)

    assert np.all(result.external_heating == pytest.approx(0.9))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("heating_index", -0.01),
        ("heating_index", 1.51),
        ("confinement_index", 0.49),
        ("confinement_index", 3.01),
        ("fuel_density_index", 0.49),
        ("fuel_density_index", 1.51),
        ("duration", 0.99),
        ("duration", 120.01),
        ("dt", 0.004),
        ("dt", 0.101),
        ("heating_index", float("nan")),
        ("duration", float("inf")),
    ],
)
def test_invalid_parameters_are_rejected(field: str, value: float) -> None:
    with pytest.raises(ValueError):
        SimulationParameters(**{field: value})


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("heating_index", True),
        ("confinement_index", np.bool_(False)),
        ("duration", "60"),
        ("dt", np.array([0.05])),
    ],
)
def test_boolean_and_non_scalar_parameters_are_rejected(
    field: str,
    value: object,
) -> None:
    with pytest.raises(TypeError):
        SimulationParameters(**{field: value})


def test_zero_heating_keeps_zero_initial_state_at_zero() -> None:
    result = simulate(SimulationParameters(heating_index=0.0))

    assert result.thermal_index[0] == pytest.approx(0.0)
    assert result.fusion_power_index[0] == pytest.approx(0.0)


def test_simulation_is_deterministic_for_same_parameters() -> None:
    parameters = SimulationParameters()
    first = simulate(parameters)
    second = simulate(parameters)

    np.testing.assert_array_equal(first.thermal_index, second.thermal_index)
    np.testing.assert_array_equal(first.fusion_power_index, second.fusion_power_index)


def test_time_grid_covers_duration_without_exceeding_requested_step() -> None:
    parameters = SimulationParameters(duration=1.0, dt=0.06)
    result = simulate(parameters)

    assert result.time[-1] == pytest.approx(1.0)
    assert np.diff(result.time).max() <= parameters.dt
    assert np.diff(result.time).max() == pytest.approx(np.diff(result.time).min())
