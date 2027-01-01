"""A simulated drive of a small petrol car. No real car is measured here.

The model is a mean value model: it knows the average air flow and pressure, not single strokes. The part that matters
for the question of this tool is complete: the control unit counts the fuel from the air that the air flow sensor
reports, the oxygen sensor in the exhaust tells it "rich" or "lean" with a delay, and the two fuel trims (short term,
long term) are the correction. All numbers of the car are assumptions of an ordinary 1.6 litre engine, see `Car`.

Many cars are simulated at the same time, every array has one entry per car.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from obd_read.pids import BY_KEY

DT = 0.1  # s, step of the simulation
STOICH = 14.7  # kg of air per kg of petrol
R_AIR = 287.0  # J/(kg K)
STEEP = 0.012  # part of the air ratio over which the oxygen sensor changes from rich to lean
SIGNALS = ("load", "ect", "stft", "ltft", "map", "rpm", "speed", "timing", "iat", "maf", "throttle", "o2", "voltage")
FAULTS = {
    "none": "healthy car",
    "maf": "air flow sensor drifts, it reads less and less",
    "leak": "air leaks in behind the sensor (a hose, not a sensor)",
    "ect": "coolant sensor drifts, it reads too cold",
    "map": "pressure sensor drifts, it reads too high",
    "o2": "oxygen sensor drifts, its voltage sinks",
}
# target speed in km/h at a time in s: start, town with stops, a country road, a fast road, town again
ROUTE = [
    (0, 0), (40, 0), (55, 32), (100, 32), (112, 0), (135, 0), (155, 50), (230, 50), (245, 0), (275, 0), (298, 50),
    (360, 50), (372, 30), (400, 30), (425, 70), (520, 70), (535, 50), (560, 50), (590, 90), (720, 90), (750, 110),
    (860, 110), (890, 70), (940, 70), (965, 0), (995, 0), (1015, 50), (1080, 50), (1095, 0), (1125, 0), (1145, 50),
    (1200, 50),
]  # fmt: skip


@dataclass(frozen=True)
class Car:
    """Assumed car. Nothing here is measured."""

    mass: float = 1300.0  # kg with the driver
    drag: float = 0.62  # m2, drag coefficient times area
    rolling: float = 0.011
    wheel: float = 0.30  # m
    final: float = 4.1
    gears: tuple[float, ...] = (3.6, 2.05, 1.35, 0.98, 0.78)
    shift_kmh: tuple[float, ...] = (18, 34, 48, 66)  # up into the next gear
    displacement: float = 1.6e-3  # m3
    idle: float = 780.0  # rpm
    torque: float = 178.0  # Nm at the pistons at 100 kPa
    thermostat: float = 89.0  # degrees C
    purge: float = 0.05  # largest part of the fuel that comes as vapour from the tank
    bend: float = 0.02  # typical difference of the error of an air flow sensor between idle and ten times the air
    learning: float = 40.0  # s, how slowly the long term trim takes over what the short term trim found


@dataclass(frozen=True)
class Fault:
    """A fault that grows in a straight line from `start` to its full size at `end`, times in s."""

    kind: str = "none"
    size: float = 0.0
    start: float = 300.0
    end: float = 1200.0

    def at(self, t):
        return self.size * np.clip((np.asarray(t, float) - self.start) / (self.end - self.start), 0, 1)


# full size at the end of the drive: part of the reading, g/s, degrees, kPa, V
FULL = {"none": 0.0, "maf": 0.20, "leak": 0.5, "ect": 25.0, "map": 12.0, "o2": 0.35}


def breathing(rpm, pressure):
    """Volumetric efficiency, the filled part of the cylinder compared with the air of the manifold."""
    return 0.62 + 0.24 * np.clip(pressure / 100, 0, 1) + 0.10 * np.exp(-(((rpm - 3600) / 2200) ** 2))


def air_flow(rpm, pressure, intake_c, displacement=Car.displacement):
    """Air into the engine in g/s from speed, pressure and temperature ("speed density")."""
    density = pressure * 1000 / (R_AIR * (intake_c + 273.15))
    return 1000 * breathing(rpm, pressure) * density * displacement / 2 * rpm / 60


def speeds(n: int, rng: np.random.Generator) -> np.ndarray:
    """The route, driven by n different drivers: speed in m/s, shape (steps, n)."""
    t = np.arange(0, ROUTE[-1][0] + DT / 2, DT)
    times, kmh = np.array(ROUTE, float).T
    base = np.interp(t, times, kmh)[:, None] * rng.normal(1, 0.03, n)
    wander = np.zeros((len(t), n))
    x = np.zeros(n)
    for i in range(len(t)):
        x += -x * DT / 12 + rng.normal(0, 0.45, n) * np.sqrt(DT)
        wander[i] = x
    v = np.where(base > 1, np.maximum(base + wander * np.minimum(base / 30, 1), 0), 0) / 3.6
    width = round(4 / DT)
    kernel = np.hanning(width + 2)[1:-1]
    kernel /= kernel.sum()
    padded = np.pad(v, ((width // 2, width - width // 2 - 1), (0, 0)), mode="edge")
    return np.apply_along_axis(np.convolve, 0, padded, kernel, mode="valid")


def tank_vapour(n: int, rng: np.random.Generator, most: float) -> np.ndarray:
    """Petrol vapour that the purge valve lets into the engine, as a part of the fuel, shape (seconds, n).

    For a minute it adds something between nothing and `most`, then the valve is closed for one to three minutes.
    This is what makes the trims of a healthy car move.
    """
    out = np.zeros((ROUTE[-1][0], n))
    for column in range(n):
        t = rng.uniform(100, 250)
        while t < len(out):
            out[int(t) : int(t) + 60, column] = rng.uniform(0, most)
            t += 60 + rng.uniform(60, 180)
    return out


def learned(size: dict[str, np.ndarray], tolerance: np.ndarray, air: float = 7.0) -> np.ndarray:
    """Long term trim that a car brings along from the days before: what it needs in town, at 7 g/s of air."""
    reported = np.maximum(air - size["leak"], 0.2) * tolerance * (1 - size["maf"])
    richer = STEEP * np.arctanh(np.minimum(size["o2"] / 0.40, 0.99))
    return np.clip(100 * ((1 + richer) * air / reported - 1), -25, 25)


def drive(faults: list[Fault], seed: int = 0, spread: float = 1.0, car: Car | None = None) -> dict[str, np.ndarray]:
    """Simulate one car per fault on the same route. Returns what a tester reads once a second, shape (seconds, n).

    spread: differences between cars of the same model (sensors, injectors, weight), 0 = always the same car.
    The driver, the weather and the noise differ in every case.
    Two extra entries, `true_maf` and `true_lambda`, are what no tester sees.
    """
    car, n = car or Car(), len(faults)
    for fault in faults:
        if fault.kind not in FAULTS:
            raise ValueError(f"unknown fault {fault.kind!r}, known: {', '.join(FAULTS)}")
    start, end = (np.array([getattr(f, k) for f in faults]) for k in ("start", "end"))
    full = {k: np.array([f.size if f.kind == k else 0.0 for f in faults]) for k in FAULTS if k != "none"}
    rng = np.random.default_rng(seed)
    v = speeds(n, rng)
    steps = len(v)
    ambient = rng.normal(15, 4, n)
    baro = rng.normal(100, 0.7, n)
    k_maf = 1 + spread * rng.normal(0, 0.015, n)
    tilt = spread * car.bend * rng.normal(0, 1, n)
    k_inj = 1 + spread * rng.normal(0, 0.02, n)
    k_map = spread * rng.normal(0, 0.8, n)
    k_ect = spread * rng.normal(0, 0.8, n)
    mass = car.mass * (1 + spread * rng.normal(0, 0.05, n)) + rng.uniform(0, 80, n)

    vapour = tank_vapour(n, rng, car.purge)
    gears, limits = np.array(car.gears), np.array(car.shift_kmh)
    ect = ambient.copy()
    begin = {k: x * np.clip(-start / (end - start), 0, 1) for k, x in full.items()}
    stft, ltft, o2 = np.zeros(n), learned(begin, k_maf * k_inj), np.full(n, 0.45)
    rich_before = np.zeros(n, bool)
    delay = 4
    line = np.ones((delay, n))
    idle_noise = np.zeros(n)
    pressure = np.full(n, 35.0)
    seconds = ROUTE[-1][0]
    out = {k: np.zeros((seconds, n)) for k in (*SIGNALS, "true_maf", "true_lambda")}

    # a tester asks for one value after the other, so the 13 values of one second are not from the same moment
    per_second = round(1 / DT)
    slot = {key: i * per_second // len(SIGNALS) for i, key in enumerate(SIGNALS)}

    for i in range(seconds * per_second):
        t = i * DT
        grown = np.clip((t - start) / (end - start), 0, 1)
        size = {k: x * grown for k, x in full.items()}
        speed = v[i]
        accel = (v[min(i + 1, steps - 1)] - v[max(i - 1, 0)]) / (2 * DT)
        gear = np.searchsorted(limits, speed * 3.6)
        idle_noise += -idle_noise * DT / 1.5 + rng.normal(0, 14, n) * np.sqrt(DT)
        cold = np.clip((70 - ect) / 60, 0, 1)
        idling = speed * 3.6 < 9
        idle = car.idle + 350 * cold + idle_noise
        coupled = speed / car.wheel * car.final * gears[gear] * 60 / (2 * np.pi)
        rpm = np.where(idling, idle, np.maximum(coupled, idle))

        rolling = np.where(speed > 0.2, car.rolling * mass * 9.81, 0)
        power = (mass * accel * 1.05 + rolling + 0.5 * 1.2 * car.drag * speed**2) * speed
        brake = np.where(power > 0, power / 0.90, power * 0.9) / (rpm * 2 * np.pi / 60)
        friction = 14 + 0.0028 * rpm + 12 * cold
        wanted = brake + friction + 6  # 6 Nm for generator and pumps
        overrun = (wanted < 0.35 * friction) & ~idling
        aim = np.clip(8 + wanted / car.torque * 100, 22, baro - 2)
        pressure += (np.where(overrun, 22, aim) - pressure) * DT / 0.25

        intake = ambient + 8 + 10 * np.exp(-speed / 8) * np.clip(ect / 90, 0, 1)
        air = air_flow(rpm, pressure, intake, car.displacement)
        # a leak lets in the same amount as long as the pressure is below about half of the outside pressure
        ratio = pressure / baro
        leak = size["leak"] * np.where(ratio < 0.53, 1, np.sqrt(np.clip((1 - ratio) / 0.47, 0, 1)))
        past_sensor = np.maximum(air - leak, 0.2)
        curve = k_maf + tilt * np.log10(past_sensor / 7)
        maf = past_sensor * curve * (1 - size["maf"]) * (1 + rng.normal(0, 0.01, n))

        ect_read = ect + k_ect - size["ect"]
        enrich = 1 + 0.18 * np.clip((55 - ect_read) / 60, 0, 1)
        closed = (t > 35) & (ect_read > 35) & ~overrun
        trims = 1 + (stft + ltft) / 100
        fuel = maf * enrich * np.where(closed, trims, 1 + ltft / 100) * k_inj / STOICH
        fuel += np.where(closed & (ect > 60) & ~idling, vapour[i // per_second], 0) * air / STOICH
        mixture = np.where(overrun, 4.0, air / (STOICH * np.maximum(fuel, 1e-3)))

        arrived = line[i % delay].copy()
        line[i % delay] = mixture
        volt = 0.45 - 0.40 * np.tanh((arrived - 1) / STEEP)
        o2 += (volt - o2) * DT / 0.15
        o2_read = np.clip(o2 - size["o2"] + rng.normal(0, 0.012, n), 0, 1.27)
        rich = o2_read > 0.45
        jump = np.where(rich != rich_before, 1.2, 0.0)
        step = np.where(rich, -1, 1) * (1.6 * DT + jump)
        rich_before = rich
        stft = np.where(closed, np.clip(stft + step, -25, 25), 0)
        learning = closed & (ect_read > 65)
        ltft = np.where(learning, np.clip(ltft + stft * DT / car.learning, -25, 25), ltft)

        fuel_heat = np.where(overrun, 0, fuel) * 44  # kW
        heating = 0.28 * fuel_heat + 1.2 * cold
        cooling = 0.018 * (ect - ambient) + np.clip((ect - car.thermostat) / 4, 0, 1) * 22
        ect = ect + (heating - cooling) * DT / 32

        load = 100 * maf / air_flow(rpm, 100.0, 25.0, car.displacement)
        now = {
            "load": load,
            "ect": ect_read, "stft": stft, "ltft": ltft,
            "map": pressure + k_map + size["map"] + rng.normal(0, 0.4, n),
            "rpm": rpm, "speed": speed * 3.6,
            "timing": np.where(overrun, 5, 12 + rpm / 180 - 0.16 * load),
            "iat": intake, "maf": maf,
            "throttle": 11 + 78 * np.clip(past_sensor / 95, 0, 1) ** 0.6 * np.sqrt(0.5 / np.clip(1 - ratio, 0.06, 1)),
            "o2": o2_read, "voltage": 14.1 + rng.normal(0, 0.03, n),
        }  # fmt: skip
        second, part = divmod(i, per_second)
        for key in SIGNALS:
            if slot[key] == part:
                out[key][second] = BY_KEY[key].seen(now[key])
        if part == 0:
            out["true_maf"][second] = air
            out["true_lambda"][second] = mixture
    return out
