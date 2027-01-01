"""One car out of the 40 with a drifting air flow sensor, and its distance from healthy cars, second by second.

The calculation takes a few seconds, so it is kept in build/scene.npz.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from obd_read.detect import KINDS, VALUES, Reference, pick, with_calculated
from obd_read.engine import FULL, Fault, drive

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "build" / "scene.npz"


def scene(kind: str = "maf", cars: int = 40, healthy: int = 60, seed: int = 2026) -> dict[str, np.ndarray]:
    """The same drives as in `race`. The car whose alarms are closest to the medians of all 40 is shown."""
    if CACHE.exists():
        return dict(np.load(CACHE))
    faults = [Fault()] * (3 * healthy) + [Fault(k, FULL[k]) for k in KINDS for _ in range(cars)]
    log = with_calculated(drive(faults, seed, 1.0))
    reference = Reference(pick(log, slice(healthy)), pick(log, slice(healthy, 2 * healthy)))
    first = 3 * healthy + KINDS.index(kind) * cars
    group = pick(log, slice(first, first + cars))
    alarms = reference.alarms(group)
    medians = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))["growing"]["faults"][kind]["values"]
    shown = [k for k in VALUES if medians[k]["median_s"]]
    miss = sum(np.nan_to_num(np.abs(alarms[k] - medians[k]["median_s"]), nan=1e4) for k in shown)
    car = int(np.argmin(miss))
    out = {"car": np.array(car), "true_maf": group["true_maf"][:, car], "true_lambda": group["true_lambda"][:, car]}
    for key in VALUES:
        out[key] = group[key][:, car]
        out["distance_" + key] = reference.distance(key, pick(group, slice(car, car + 1)))[:, 0] / reference.limit[key]
        out["alarm_" + key] = np.array(alarms[key][car])
    CACHE.parent.mkdir(exist_ok=True)
    np.savez_compressed(CACHE, **out)
    return out


if __name__ == "__main__":
    data = scene()
    print("car", int(data["car"]), {k: float(data["alarm_" + k]) for k in VALUES})
