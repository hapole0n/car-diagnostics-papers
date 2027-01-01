"""All numbers of the README come from here: `obd-read reproduce --write` calculates them and writes results.json."""

from __future__ import annotations

import json
from pathlib import Path

from obd_read.detect import assumptions, averaging, pattern, race, threshold
from obd_read.engine import FAULTS, FULL

SECONDS = 25  # a median may move by this much when another version of numpy rounds differently
PARTS = {
    "growing": lambda: race(),
    "old_other_cars": lambda: threshold(spread=1.0),
    "old_same_car": lambda: threshold(spread=0.0),
    "pattern": pattern,
    "averaging": averaging,
    "assumptions": assumptions,
}


def measure(only: str | None = None) -> dict:
    return {
        "note": "All of this is simulated. Times are seconds of a drive of 1200 s, a growing fault begins at 300 s.",
        "full_fault": {k: FULL[k] for k in FAULTS if k != "none"},
        **{name: make() for name, make in PARTS.items() if only in (None, name)},
    }


def write(path: Path, result: dict) -> None:
    path.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def differences(old: dict, new: dict) -> list[str]:
    """Where a new calculation does not agree with the stored one. Parts that were not calculated are left out."""
    out = []
    for kind, was in old["growing"]["faults"].items() if "growing" in new else []:
        now = new["growing"]["faults"][kind]
        if was["order"][:1] != now["order"][:1]:
            out.append(f"growing, {kind}: first was {was['order'][:1]}, now {now['order'][:1]}")
        for key, row in was["values"].items():
            a, b = row["median_s"], now["values"][key]["median_s"]
            if (a is None) != (b is None) or (a is not None and abs(a - b) > SECONDS):
                out.append(f"growing, {kind}, {key}: {a} s before, {b} s now")
    for group in {"old_other_cars", "old_same_car"} & set(new):
        for kind, was in old[group]["faults"].items():
            for key, a in was["sizes"].items():
                b = new[group]["faults"][kind]["sizes"][key]
                if (a is None) != (b is None) or (a is not None and abs(a - b) > 0.1 * FULL[kind]):
                    out.append(f"{group}, {kind}, {key}: {a} before, {b} now")
    for name, was in old["assumptions"].items() if "assumptions" in new else []:
        for key, a in was.items():
            b = new["assumptions"][name][key]
            if (a is None) != (b is None) or (a is not None and abs(a - b) > 0.02):
                out.append(f"assumptions, {name}, {key}: {a} before, {b} now")
    for kind, was in old["pattern"].items() if "pattern" in new else []:
        for place, value in was.items():
            if abs(value - new["pattern"][kind][place]) > 0.5:
                out.append(f"pattern, {kind}, {place}: {value} before, {new['pattern'][kind][place]} now")
    return out
