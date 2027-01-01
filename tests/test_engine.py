"""The simulated car against things that can be calculated on paper."""

import numpy as np
import pytest
from conftest import KINDS, QUIET

from obd_read.engine import FULL, ROUTE, SIGNALS, Fault, air_flow, breathing, drive, tank_vapour
from obd_read.pids import BY_KEY

WARM = slice(480, 1200)


def column(kind):
    return KINDS.index(kind)


def test_air_flow_is_the_gas_law():
    """1.6 litres, 3000 rpm: 40 litres of air a second. At 100 kPa and 20 degrees a litre weighs 1.189 g."""
    assert air_flow(3000, 100.0, 20.0) / breathing(3000, 100.0) == pytest.approx(40 * 1.189, rel=1e-3)
    assert air_flow(3000, 100.0, 0.0) / air_flow(3000, 100.0, 40.0) == pytest.approx(313.15 / 273.15)


def test_mixture_of_a_warm_healthy_car_is_right(always):
    burning = always["true_lambda"][WARM, column("none")]
    burning = burning[burning < 2]  # in overrun no fuel is injected
    assert burning.mean() == pytest.approx(1, abs=0.01)


def test_trims_give_back_what_the_air_flow_sensor_hides(always):
    """A sensor that reports 80 % needs 1 / 0.8 = 125 % of the fuel. The control unit has to find these 25 % itself."""
    assert always["trim"][WARM, column("maf")].mean() == pytest.approx(100 * (1 / (1 - FULL["maf"]) - 1), abs=1)
    burning = always["true_lambda"][WARM, column("maf")]
    assert burning[burning < 2].mean() == pytest.approx(1, abs=0.02)


def test_a_leak_counts_at_idle_and_vanishes_at_a_large_air_flow(always):
    """The leak gives the same 0.5 g/s everywhere. Half a minute into a stop the trims have had time to find that."""
    k = column("leak")
    stop = slice(985, 995)
    air = always["true_maf"][stop, k].mean()
    assert always["speed"][stop, k].max() == 0
    assert always["trim"][stop, k].mean() == pytest.approx(100 * (air / (air - FULL["leak"]) - 1), abs=2)
    much = always["true_maf"][WARM, k] > 15
    assert always["trim"][WARM, k][much].mean() < 6


def test_a_value_that_the_control_unit_does_not_use_changes_no_trim(always):
    for kind in ("map", "ect"):
        assert abs(always["trim"][WARM, column(kind)] - always["trim"][WARM, column("none")]).mean() < 2.5
        assert abs(always["trim"][WARM, column(kind)].mean()) < 1


def test_own_values_are_off_by_the_size_of_the_fault(growing):
    """At the end of the drive the fault has its full size."""
    last = slice(1170, 1200)
    for kind in ("map", "ect"):
        read, right = (growing[kind][last, column(k)].mean() for k in (kind, "none"))
        sign = 1 if kind == "map" else -1
        assert read - right == pytest.approx(sign * FULL[kind], abs=4)


def test_air_flow_sensor_reads_too_little(always):
    k = column("maf")
    assert always["maf"][WARM, k].sum() / always["true_maf"][WARM, k].sum() == pytest.approx(1 - FULL["maf"], abs=0.01)


def test_the_loop_hides_the_drift_of_its_own_oxygen_sensor(always):
    """The control unit pulls the mean voltage back to 0.45 V, whatever the sensor adds."""
    volts = [always["o2"][WARM, column(k)] for k in ("none", "o2")]
    speed = always["speed"][WARM, 0] > 45
    assert abs(volts[1][speed].mean() - volts[0][speed].mean()) < 0.35 * FULL["o2"]


def test_route_is_driven_and_the_engine_warms_up(always):
    speed, coolant = always["speed"][:, 0], always["ect"][:, 0]
    assert speed.max() == pytest.approx(max(v for _, v in ROUTE), abs=8)
    assert speed[5:30].max() == 0
    assert coolant[0] < 30
    assert 84 < coolant[WARM].min() <= coolant[WARM].max() < 96


@pytest.mark.parametrize("key", SIGNALS)
def test_a_tester_sees_only_steps_of_the_bytes(always, key):
    raw = (always[key] - BY_KEY[key].offset) / BY_KEY[key].step
    assert np.allclose(raw, np.rint(raw), atol=1e-6)


def test_vapour_from_the_tank_makes_the_trims_go_down():
    rng = np.random.default_rng(1)
    vapour = tank_vapour(200, rng, 0.05)
    assert vapour.shape == (ROUTE[-1][0], 200)
    assert vapour.max() <= 0.05
    assert 0.2 < (vapour > 0).mean() < 0.45  # one minute of every two to four
    assert not tank_vapour(3, rng, 0.0).any()


def test_same_seed_same_drive_and_unknown_faults(always):
    again = drive([Fault(k, FULL[k], -2, -1) for k in KINDS], seed=5, spread=0.0, car=QUIET)
    assert np.array_equal(again["rpm"], always["rpm"])
    with pytest.raises(ValueError, match="unknown fault"):
        drive([Fault("gremlin", 1.0)])


def test_fault_grows_in_a_straight_line():
    fault = Fault("maf", 0.2, 300, 1200)
    assert fault.at([0, 300, 750, 1200, 5000]) == pytest.approx([0, 0, 0.1, 0.2, 0.2])
