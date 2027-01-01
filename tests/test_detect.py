import numpy as np
import pytest

from obd_read.detect import (
    HOLD,
    PARTS,
    START,
    averaging,
    crossing,
    first_alarm,
    held,
    pick,
    race,
    rolling,
    with_calculated,
)
from obd_read.engine import air_flow


def test_rolling_mean_against_a_loop():
    x = np.random.default_rng(1).normal(size=(200, 3))
    slow = np.array([x[max(0, i - 59) : i + 1].mean(0) for i in range(200)])
    assert np.allclose(rolling(x, 60), slow)


def test_held_against_a_loop():
    x = np.abs(np.random.default_rng(2).normal(size=(80, 2)))
    slow = np.array([x[i - HOLD + 1 : i + 1].min(0) if i >= HOLD - 1 else [0, 0] for i in range(80)])
    assert np.allclose(held(x), slow)


def test_first_alarm():
    x = np.zeros((600, 3))
    x[100:120, 0] = 9  # before the fault can begin: does not count
    x[400:, 1] = 9
    assert np.array_equal(first_alarm(x, 5.0), [np.nan, 400, np.nan], equal_nan=True)
    assert START == 300


def test_calculated_values():
    log = {"stft": np.array([[2.0]]), "ltft": np.array([[-1.0]]), "rpm": np.array([[2000.0]])}
    log |= {"map": np.array([[50.0]]), "iat": np.array([[20.0]]), "maf": np.array([[9.0]])}
    out = with_calculated(log)
    assert out["trim"][0, 0] == 1.0
    assert out["balance"][0, 0] == pytest.approx(9.0 / air_flow(2000, 50.0, 20.0))


def test_crossing_between_two_sizes():
    share = np.array([0, 0, 0, 0, 0.25, 0.75, 1, 1, 1, 1])
    assert crossing(share) == pytest.approx((PARTS[4] + PARTS[5]) / 2)
    assert crossing(np.ones(10)) == PARTS[0]


def test_averaging_helps_against_chance_and_not_against_drift():
    """Mean size of a normal error is sigma * sqrt(2 / pi), and it falls with the root of n."""
    rows = {r["n"]: r for r in averaging()}
    for n, row in rows.items():
        assert row["random"] == pytest.approx(0.2 * np.sqrt(2 / np.pi / n), rel=0.06)
        assert row["drift"] == pytest.approx(1.0, abs=0.02)


@pytest.fixture(scope="module")
def small():
    return race(cars=8, healthy=16, seed=11)


def test_air_flow_sensor_shows_its_own_drift_last(small):
    """The trims and the calculated balance show the drift clearly earlier than the reading of the sensor."""
    found = small["faults"]["maf"]["values"]
    own = found["maf"]["median_s"] or 1200
    for key in ("trim", "ltft", "balance"):
        assert found[key]["median_s"] < own - 100


def test_coolant_sensor_shows_its_own_drift_first(small):
    assert small["faults"]["ect"]["order"][0] == "ect"


def test_healthy_cars_raise_few_alarms(small):
    assert sum(small["false_alarms"].values()) < 0.2 * 16 * len(small["false_alarms"])


def test_pick_takes_cars():
    log = {"a": np.arange(12).reshape(3, 4)}
    assert pick(log, slice(1, 3))["a"].tolist() == [[1, 2], [5, 6], [9, 10]]
