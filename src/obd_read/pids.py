"""The running values of service 01: how two bytes become a temperature or an air flow.

The formulas are those of SAE J1979 (ISO 15031-5). They are written down here from general knowledge of the
standard, the document itself is not quoted. `tests/test_pids.py` compares them with examples that are published
in many places.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Pid:
    """One running value. value = raw * step + offset, raw is an unsigned number of `size` bytes, high byte first."""

    number: int
    key: str
    name: str
    unit: str
    size: int
    step: float
    offset: float
    formula: str

    @property
    def top(self) -> int:
        return 256**self.size - 1

    @property
    def low(self) -> float:
        return self.offset

    @property
    def high(self) -> float:
        return self.top * self.step + self.offset

    def decode(self, data: bytes) -> float:
        if len(data) < self.size:
            raise ValueError(f"PID {self.number:02X} needs {self.size} bytes, got {len(data)}")
        return int.from_bytes(data[: self.size], "big") * self.step + self.offset

    def encode(self, value: float) -> bytes:
        return int(self.raw(value)).to_bytes(self.size, "big")

    def raw(self, value):
        """Nearest number that fits into the bytes. Works on arrays too."""
        return np.clip(np.rint((np.asarray(value, float) - self.offset) / self.step), 0, self.top)

    def seen(self, value):
        """What a tester shows for a true value: rounded to the step of the bytes and cut at both ends."""
        return self.raw(value) * self.step + self.offset


_ROWS = [
    Pid(0x04, "load", "Calculated engine load", "%", 1, 100 / 255, 0, "A * 100 / 255"),
    Pid(0x05, "ect", "Coolant temperature", "°C", 1, 1, -40, "A - 40"),
    Pid(0x06, "stft", "Short term fuel trim, bank 1", "%", 1, 100 / 128, -100, "A * 100 / 128 - 100"),
    Pid(0x07, "ltft", "Long term fuel trim, bank 1", "%", 1, 100 / 128, -100, "A * 100 / 128 - 100"),
    Pid(0x0B, "map", "Intake manifold pressure", "kPa", 1, 1, 0, "A"),
    Pid(0x0C, "rpm", "Engine speed", "rpm", 2, 1 / 4, 0, "(256 A + B) / 4"),
    Pid(0x0D, "speed", "Vehicle speed", "km/h", 1, 1, 0, "A"),
    Pid(0x0E, "timing", "Ignition timing advance", "°", 1, 1 / 2, -64, "A / 2 - 64"),
    Pid(0x0F, "iat", "Intake air temperature", "°C", 1, 1, -40, "A - 40"),
    Pid(0x10, "maf", "Mass air flow", "g/s", 2, 1 / 100, 0, "(256 A + B) / 100"),
    Pid(0x11, "throttle", "Throttle position", "%", 1, 100 / 255, 0, "A * 100 / 255"),
    Pid(0x14, "o2", "Oxygen sensor 1, voltage", "V", 1, 1 / 200, 0, "A / 200"),
    Pid(0x1F, "runtime", "Time since engine start", "s", 2, 1, 0, "256 A + B"),
    Pid(0x2F, "fuel", "Fuel level", "%", 1, 100 / 255, 0, "A * 100 / 255"),
    Pid(0x33, "baro", "Barometric pressure", "kPa", 1, 1, 0, "A"),
    Pid(0x42, "voltage", "Control module voltage", "V", 2, 1 / 1000, 0, "(256 A + B) / 1000"),
    Pid(0x44, "lambda", "Commanded air-fuel equivalence ratio", "", 2, 2 / 65536, 0, "(256 A + B) * 2 / 65536"),
    Pid(0x46, "ambient", "Ambient air temperature", "°C", 1, 1, -40, "A - 40"),
    Pid(0x5C, "oil", "Engine oil temperature", "°C", 1, 1, -40, "A - 40"),
    Pid(0x5E, "rate", "Engine fuel rate", "L/h", 2, 1 / 20, 0, "(256 A + B) / 20"),
]
PIDS = {p.number: p for p in _ROWS}
BY_KEY = {p.key: p for p in _ROWS}


def supported(data: bytes, base: int = 0x00) -> list[int]:
    """Answer to PID 00, 20, 40 ...: four bytes, the highest bit stands for the first number after the base."""
    if len(data) != 4:
        raise ValueError("the list of supported PIDs has four bytes")
    bits = int.from_bytes(data, "big")
    return [base + i + 1 for i in range(32) if bits >> (31 - i) & 1]
