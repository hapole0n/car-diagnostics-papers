"""Which running value shows a drifting sensor first?

Every value gets the same treatment, so that none has an advantage:

1. mean of the last 60 seconds,
2. distance from the mean of 60 healthy cars at the same second of the route, in standard deviations of these cars,
3. alarm when the distance stays above a limit for 10 seconds. The limit is the largest distance that any of 60 other
   healthy cars reached with the same rule. So each value raises a false alarm in about one of 60 healthy drives,
   and a third group of healthy cars checks that.

Two values are calculated from others: the sum of both trims, and the measured air flow divided by the one that
follows from pressure, speed and temperature.
"""

from __future__ import annotations

import numpy as np

from obd_read.engine import FAULTS, FULL, SIGNALS, Car, Fault, air_flow, drive
from obd_read.pids import BY_KEY

WINDOW, HOLD, START = 60, 10, 300
CALCULATED = {"trim": "Both fuel trims together", "balance": "Air flow, measured / calculated"}
VALUES = (*SIGNALS, *CALCULATED)
OWN = {"maf": "maf", "ect": "ect", "map": "map", "o2": "o2"}  # the value of the sensor that fails
KINDS = tuple(k for k in FAULTS if k != "none")


def name(key: str) -> str:
    return CALCULATED.get(key) or BY_KEY[key].name


def with_calculated(log: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    calculated = np.maximum(air_flow(log["rpm"], log["map"], log["iat"]), 0.3)
    return log | {"trim": log["stft"] + log["ltft"], "balance": log["maf"] / calculated}


def rolling(x: np.ndarray, width: int = WINDOW) -> np.ndarray:
    """Mean of the last `width` seconds, at the beginning of what there is."""
    total = np.cumsum(np.vstack([np.zeros((1, x.shape[1])), x]), 0)
    end = np.arange(1, len(x) + 1)
    begin = np.maximum(end - width, 0)
    return (total[end] - total[begin]) / (end - begin)[:, None]


def held(x: np.ndarray, width: int = HOLD) -> np.ndarray:
    """Smallest value of the last `width` seconds: what the distance did not fall below."""
    out = x.copy()
    for k in range(1, width):
        out[k:] = np.minimum(out[k:], x[:-k])
    out[: width - 1] = 0
    return out


def first_alarm(distance: np.ndarray, limit: float) -> np.ndarray:
    """Second of the alarm for every car, nan if there was none."""
    hit = distance > limit
    hit[:START] = False
    return np.where(hit.any(0), hit.argmax(0), np.nan)


class Reference:
    """Healthy cars: mean, standard deviation and limit for every value."""

    def __init__(self, healthy: dict[str, np.ndarray], other: dict[str, np.ndarray]):
        self.mean, self.sd, self.limit = {}, {}, {}
        for key in VALUES:
            smooth = rolling(healthy[key])
            self.mean[key] = smooth.mean(1, keepdims=True)
            step = BY_KEY[key].step if key in BY_KEY else 1e-3
            self.sd[key] = np.maximum(smooth.std(1, ddof=1, keepdims=True), step / 4)
            self.limit[key] = float(self.distance(key, other)[START:].max())

    def distance(self, key: str, log: dict[str, np.ndarray]) -> np.ndarray:
        return held(np.abs(rolling(log[key]) - self.mean[key]) / self.sd[key])

    def alarms(self, log: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
        return {key: first_alarm(self.distance(key, log), self.limit[key]) for key in VALUES}


def pick(log: dict[str, np.ndarray], part: slice) -> dict[str, np.ndarray]:
    return {k: x[:, part] for k, x in log.items()}


def race(cars=40, healthy=60, spread=1.0, seed=2026, kinds: tuple[str, ...] = KINDS, car: Car | None = None) -> dict:
    """Times of the first alarm for every fault and every value. Everything is simulated."""
    faults = [Fault()] * (3 * healthy) + [Fault(k, FULL[k]) for k in kinds for _ in range(cars)]
    log = with_calculated(drive(faults, seed, spread, car))
    groups = [pick(log, slice(i * healthy, (i + 1) * healthy)) for i in range(3)]
    reference = Reference(groups[0], groups[1])
    false_alarms = {k: int(np.isfinite(a).sum()) for k, a in reference.alarms(groups[2]).items()}
    result = {"cars": cars, "healthy": healthy, "spread": spread, "false_alarms": false_alarms, "faults": {}}
    for i, kind in enumerate(kinds):
        part = pick(log, slice(3 * healthy + i * cars, 3 * healthy + (i + 1) * cars))
        result["faults"][kind] = summary(kind, reference.alarms(part), part, cars)
    return result


def summary(kind: str, alarms: dict[str, np.ndarray], log: dict[str, np.ndarray], cars: int) -> dict:
    """Medians count a car without an alarm as "later than all others". A value counts as shown in half of the cars."""
    times = np.array([alarms[k] for k in VALUES])
    filled = np.where(np.isfinite(times), times, np.inf)
    rows, fault = {}, Fault(kind, FULL[kind])
    earliest = filled.min(0)
    for key, row in zip(VALUES, filled, strict=True):
        middle = float(np.median(row))
        rows[key] = {
            "shown_in": int(np.isfinite(row).sum()),
            "median_s": round(middle) if np.isfinite(middle) else None,
            "fault_then": round(float(fault.at(middle)), 4) if np.isfinite(middle) else None,
            "first_in": int((np.isfinite(row) & (row == earliest)).sum()),
        }
    order = sorted((k for k in VALUES if rows[k]["median_s"] is not None), key=lambda k: rows[k]["median_s"])
    trim = np.abs(rolling(log["trim"]))
    rule = np.where(np.isfinite(first_alarm(held(trim), 10.0)), first_alarm(held(trim), 10.0), np.inf)
    return {
        "cars": cars,
        "order": order,
        "values": rows,
        "trim_above_10_percent_s": round(float(np.median(rule))) if np.isfinite(np.median(rule)) else None,
    }


ASSUMPTIONS = {
    "as above, with fewer cars": {},
    "other drivers, weather and cars": {"seed": 1},
    "cars of a model differ half as much": {"spread": 0.5},
    "cars of a model differ twice as much": {"spread": 2.0},
    "no petrol vapour from the tank": {"car": Car(purge=0.0)},
    "twice the vapour": {"car": Car(purge=0.10)},
    "long term trim learns four times slower": {"car": Car(learning=160.0)},
    "first version of the model": {"car": Car(purge=0.0, bend=0.0)},
}


def assumptions(cars: int = 30, healthy: int = 40) -> dict:
    """The drift of the air flow sensor again, with other assumptions about the cars. Size of the error at the alarm."""
    out = {}
    for name_, change in ASSUMPTIONS.items():
        found = race(cars, healthy, kinds=("maf",), **change)["faults"]["maf"]
        out[name_] = {k: found["values"][k]["fault_then"] for k in ("balance", "trim", "ltft", "stft", "load", "maf")}
    return out


PARTS = (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.65, 0.8, 1.0)


def threshold(cars: int = 12, healthy: int = 60, spread: float = 1.0, seed: int = 2027) -> dict:
    """How large must a fault be until a value shows it? The fault is old here: it has the same size during the whole
    drive and the control unit has already learned to live with it. This stands for a drift over weeks.

    For every value: the size at which half of the cars raise an alarm, between two tested sizes on a straight line.
    The smallest tested size (5 % of the full fault) means "this size or less".
    """
    faults = [Fault()] * (2 * healthy)
    faults += [Fault(k, FULL[k] * part, -2, -1) for k in KINDS for part in PARTS for _ in range(cars)]
    log = with_calculated(drive(faults, seed, spread))
    reference = Reference(pick(log, slice(healthy)), pick(log, slice(healthy, 2 * healthy)))
    alarms = reference.alarms(pick(log, slice(2 * healthy, None)))
    result = {"cars": cars, "healthy": healthy, "spread": spread, "faults": {}}
    for i, kind in enumerate(KINDS):
        sizes = {}
        for key in VALUES:
            block = np.isfinite(alarms[key][i * len(PARTS) * cars : (i + 1) * len(PARTS) * cars])
            share = np.maximum.accumulate(block.reshape(len(PARTS), cars).mean(1))
            sizes[key] = round(FULL[kind] * crossing(share), 4) if share[-1] >= 0.5 else None
        order = sorted((k for k in VALUES if sizes[k] is not None), key=lambda k: sizes[k])
        result["faults"][kind] = {"order": order, "sizes": sizes}
    return result


def crossing(share: np.ndarray, middle: float = 0.5) -> float:
    """Part of the full fault at which the rising share of alarms passes the middle."""
    k = int(np.argmax(share >= middle))
    if k == 0:
        return PARTS[0]
    return float(PARTS[k - 1] + (middle - share[k - 1]) / (share[k] - share[k - 1]) * (PARTS[k] - PARTS[k - 1]))


def pattern(cars: int = 20, seed: int = 7) -> dict:
    """Both trims at idle and at a large air flow, with the full fault from the first second on."""
    kinds = ("none", "maf", "leak")
    log = with_calculated(drive([Fault(k, FULL[k], -2, -1) for k in kinds for _ in range(cars)], seed))
    warm = np.arange(len(log["trim"]))[:, None] > 480
    out = {}
    for i, kind in enumerate(kinds):
        part = pick(log, slice(i * cars, (i + 1) * cars))
        idle, much = (warm & (part["speed"] < 1)), (warm & (part["maf"] > 15))
        out[kind] = {
            "idle": round(float(part["trim"][idle].mean()), 1),
            "much_air": round(float(part["trim"][much].mean()), 1),
        }
    return out


def averaging(counts=(1, 10, 100, 1000), noise=0.02, drift=0.10, trials=4000, seed=3) -> list[dict]:
    """Mean error of an air flow of 10 g/s after averaging n readings, with random errors only and with a drift."""
    rng = np.random.default_rng(seed)
    rows = []
    for n in counts:
        mean = 10 * (1 + noise * rng.normal(size=(trials, n)).mean(1))
        rows.append(
            {
                "n": n,
                "random": round(float(np.abs(mean - 10).mean()), 4),
                "drift": round(float(np.abs(mean * (1 - drift) - 10).mean()), 4),
            }
        )
    return rows
