import pytest

from obd_read.detect import with_calculated
from obd_read.engine import FAULTS, FULL, Car, Fault, drive

KINDS = list(FAULTS)
QUIET = Car(purge=0.0)  # without vapour from the tank the trims can be calculated on paper


@pytest.fixture(scope="session")
def always():
    """Six equal cars, one per kind of fault, the full fault from the first second on. Column = place in KINDS."""
    return with_calculated(drive([Fault(k, FULL[k], -2, -1) for k in KINDS], seed=5, spread=0.0, car=QUIET))


@pytest.fixture(scope="session")
def growing():
    """The same six cars, the fault grows from second 300 on."""
    return with_calculated(drive([Fault(k, FULL[k]) for k in KINDS], seed=5, spread=0.0, car=QUIET))
