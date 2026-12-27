"""Draws the moving pictures: banner, race of the values, the control loop, diode and transistor.

    pip install -e ".[pictures]"
    python tools/films.py                    # all
    python tools/films.py banner race        # some
    python tools/films.py --films out        # also as mp4 (needs ffmpeg)

The numbers in the pictures come from the simulation in src/obd_read and from results.json, none is typed in.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools" / "style"), str(ROOT / "src")]

import film  # noqa: E402
import numpy as np  # noqa: E402
from okna import BLACK, BLUE, GOLD, GREEN, NAVY, RED, SCOPE, WHITE, Box, Screen  # noqa: E402
from scene import scene  # noqa: E402

from obd_read.engine import FULL, Fault  # noqa: E402

OUT = ROOT / "docs" / "assets"
MP4: list[Path] = []
DARK, DIM, PAPER, INK = (0, 16, 8), (30, 92, 52), (255, 255, 225), (84, 84, 84)
RESULTS = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))


def save(frames: list[Screen], name: str, ms: list[int] | int) -> None:
    """GIF with the exact colours, twice as large as drawn. With --films also H.264."""
    times = ms if isinstance(ms, list) else [ms] * len(frames)
    colours, _, size = film.save_gif(frames, OUT / f"{name}.gif", times)
    print(f"{name}: {len(frames)} frames, {sum(times) / 1000:.1f} s, {colours} colours, {size / 1e6:.2f} MB")
    for folder in MP4:
        folder.mkdir(parents=True, exist_ok=True)
        w, h = frames[0].w * 2, frames[0].h * 2 // 2 * 2
        size_in = ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", "25", "-i", "-"]
        how = ["-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
        path = folder / f"{name}.mp4"
        run = subprocess.Popen(["ffmpeg", "-v", "error", "-y", *size_in, *how, "-map_metadata", "-1", path], stdin=-1)
        end = sent = 0
        for frame, t in zip(frames, times, strict=True):
            end += t
            raw = np.asarray(frame.big(2)).tobytes()
            while sent * 40 < end:
                run.stdin.write(raw)
                sent += 1
        run.stdin.close()
        if run.wait():
            raise RuntimeError(f"ffmpeg could not write {path}")


def wrap(s: Screen, text: str, width: int, f="ui") -> list[str]:
    rows, row = [], ""
    for word in text.split():
        if row and s.width(f"{row} {word}", f) > width:
            rows.append(row)
            row = word
        else:
            row = f"{row} {word}".strip()
    return [*rows, row]


def message(s: Screen, x: int, y: int, w: int, title: str, rows: list[str], icon="warning") -> None:
    """A message box with one button."""
    h = 74 + 15 * len(rows)
    c = s.window(x, y, w, h, title)
    s.icon(icon, c.x + 10, c.y + 12, 32)
    s.lines(c.x + 54, c.y + 12, rows)
    s.button(Box(x + w // 2 - 37, y + h - 34, 75, 23), "OK")


# banner ---------------------------------------------------------------------------------------------------------------
ROWS = [
    ("speed", "Speed", "km/h", 0), ("rpm", "Engine speed", "rpm", 0), ("ect", "Coolant", "C", 0),
    ("map", "Manifold pressure", "kPa", 0), ("stft", "Short term fuel trim", "%", 1),
    ("ltft", "Long term fuel trim", "%", 1), ("trim", "Both trims together", "%", 1),
    ("balance", "Air, measured/calc.", "", 2), ("load", "Engine load", "%", 0), ("maf", "Air flow sensor", "g/s", 1),
]  # fmt: skip


def tester(s: Screen, b: Box, data, t: int) -> None:
    """Screen of a tester: value and distance from healthy cars. The mark in the bar is the limit."""
    s.rect(b, DARK)
    s.text(b.x + 6, b.y + 2, f"SIMULATED DRIVE   {t // 60:02d}:{t % 60:02d}", "monob", GREEN)
    s.d.line([(b.x + 4, b.y + 18), (b.r - 5, b.y + 18)], fill=DIM)
    for i, (key, name, unit, digits) in enumerate(ROWS):
        y = b.y + 21 + i * 17
        alarm = data["alarm_" + key]
        late = np.isfinite(alarm) and t >= alarm
        if late:
            s.rect(Box(b.x + 2, y, b.w - 4, 16), RED)
        ink = WHITE if late else GREEN
        s.text(b.x + 6, y + 1, name, "mono", ink)
        s.text(b.x + 197, y + 1, f"{data[key][t]:.{digits}f}", "mono", ink, anchor="ra")
        s.text(b.x + 201, y + 1, unit, "mono", ink)
        away = min(float(data["distance_" + key][t]), 1.3) / 1.3
        x0, w = b.x + 238, b.w - 246
        s.rect(Box(x0, y + 5, w, 6), (90, 0, 0) if late else (0, 44, 22))
        s.rect(Box(x0, y + 5, max(1, round(w * away)), 6), ink)
        mark = x0 + round(w / 1.3)
        s.d.line([(mark, y + 2), (mark, y + 13)], fill=GOLD)


def notepad_text() -> list[tuple[str, bool]]:
    """The introduction of the paper of 2024 as lines, True for the statement that is tested."""
    text = (ROOT / "coursework" / "2024_operating_parameters.pl.md").read_text(encoding="utf-8")
    paragraphs = [p for p in text.split("\n\n") if not p.startswith("#")][2:4]
    claim = "Dzięki temu każdy parametr jest bezpośrednio związany z odpowiednim czujnikiem,"
    s, out = Screen(10, 10), []
    for p in paragraphs:
        before, middle, after = p.partition(claim)
        out += [(r, False) for r in wrap(s, before, 216)] if before else []
        out += [(r, True) for r in wrap(s, middle, 216)] if middle else []
        out += [(r, False) for r in wrap(s, after, 216)] if after else []
        out.append(("", False))
    return out


def banner() -> None:
    data, text = scene(), notepad_text()
    base = Screen(840, 280)
    status = ["2024 to 2026", "texts in Polish and English"]
    c = base.window(8, 8, 256, 240, "car-diagnostics-papers", "notepad", menu=["File", "Edit", "Help"], status=status)
    base.text(c.x + 9, c.y + 3, "Car diagnostics", "h2", NAVY)
    base.lines(c.x + 10, c.y + 36, ["Two papers and a talk, and a", "test of one sentence:"], "lead", step=18)
    base.lines(c.x + 10, c.y + 79, ["Which value shows a", "drifting sensor first?"], "leadb", step=18)
    facts = [("chart", "13 running values, simulated"), ("notepad", "20 notes in the old texts")]
    for i, (icon, line) in enumerate(facts):
        base.icon(icon, c.x + 10, c.b - 44 + i * 21, 16)
        base.text(c.x + 33, c.b - 42 + i * 21, line)
    n, hold = 74, 34
    times = np.r_[np.linspace(560, 1050, n), np.linspace(1052, 1100, hold)].astype(int)
    last = int(data["alarm_maf"])
    claim = next(i for i, (_, mark) in enumerate(text) if mark)
    fault, frames = Fault("maf", FULL["maf"]), []
    for i, t in enumerate(times):
        s = base.copy()
        note = f"the sensor reads {fault.at(t):.1%} too little"
        c = s.window(270, 8, 316, 240, "tester.exe", "chart", active=t < last, status=[note])
        tester(s, Box(c.x, c.y, c.w, c.h), data, int(t))
        c = s.window(592, 8, 240, 240, "paper_2024.txt", "notepad", active=False, menu=["File", "Edit"])
        page = Box(c.x, c.y, c.w, c.h)
        s.sunken(page, WHITE)
        rows = (page.h - 8) // 15
        top = min(max(0, claim - rows + 6 + 0), round(i / 5))
        for k, (line, mark) in enumerate(text[top : top + rows]):
            y = page.y + 5 + k * 15
            if mark and t >= data["alarm_balance"]:
                s.rect(Box(page.x + 4, y - 1, page.w - 8, 15), NAVY)
            s.text(page.x + 7, y, line, "ui", WHITE if mark and t >= data["alarm_balance"] else BLACK)
        if t >= last + 20:
            rows = ["2024: every parameter is tied to its sensor.", "Not here: its own value is the last of the"]
            message(s, 274, 16, 308, "paper_2024.txt", [*rows, "five that show the drift."])
        s.taskbar([("notepad", "car-diagnostics-papers"), ("chart", "tester.exe"), ("notepad", "paper_2024.txt")],
                  "27.12.2026", active=1 if t < last else 2)  # fmt: skip
        frames.append(s)
    save(frames, "banner", 125)


# race -----------------------------------------------------------------------------------------------------------------
LANES = [
    ("balance", "Air flow, measured / calculated", "from four values"),
    ("trim", "Both fuel trims together", "PID 06 + 07"),
    ("ltft", "Long term fuel trim", "PID 07"),
    ("load", "Calculated engine load", "PID 04"),
    ("maf", "Air flow, the sensor itself", "PID 10"),
    ("stft", "Short term fuel trim", "PID 06"),
    ("o2", "Oxygen sensor", "PID 14"),
    ("map", "Manifold pressure", "PID 0B"),
]


def race() -> None:
    data, fault = scene(), Fault("maf", FULL["maf"])
    w, h = 760, 412
    base = Screen(w, h)
    title = "One of 40 simulated cars: the air flow sensor reads less and less"
    c = base.window(
        6, 6, w - 12, h - 12, title, "chart", status=["bar in the lane: distance from 60 healthy cars", "line: limit"]
    )
    order = sorted(LANES, key=lambda r: float(np.nan_to_num(data["alarm_" + r[0]], nan=1e9)))
    top, lane, x0, x1 = c.y + 42, 38, c.x + 206, c.r - 120
    span = range(300, 1200)
    frames, steps = [], np.r_[np.arange(300, 1200, 10), [1199] * 22]
    for t in steps:
        t = int(t)
        s = base.copy()
        s.text(c.x + 10, c.y + 11, f"{t // 60:02d}:{t % 60:02d}", "leadb")
        s.text(c.x + 62, c.y + 12, "error of the sensor", "ui")
        s.progress(Box(x0, c.y + 9, x1 - x0, 20), fault.at(t) / FULL["maf"], BLUE)
        s.text(x1 + 10, c.y + 11, f"{fault.at(t):.1%}", "leadb", BLUE)
        for i, (key, name, source) in enumerate(order):
            y = top + i * lane
            b = Box(x0, y, x1 - x0, lane - 5)
            alarm = float(data["alarm_" + key])
            late = t >= alarm
            s.text(c.x + 10, y + 3, name, "uib" if late else "ui", RED if late else BLACK)
            s.text(c.x + 10, y + 17, source, "small", INK)
            s.rect(b, SCOPE)
            seen = data["distance_" + key][span.start : t + 1]
            limit = b.b - 1 - round((b.h - 2) / 1.35)
            for k, away in enumerate(seen):
                x = b.x + k * b.w // len(span)
                tall = round(min(float(away), 1.35) / 1.35 * (b.h - 2))
                if tall:
                    s.d.line([(x, b.b - 1 - tall), (x, b.b - 1)], fill=RED if span.start + k >= alarm else GREEN)
            for x in range(b.x, b.r, 4):
                s.d.point([(x, limit), (x + 1, limit)], fill=GOLD)
            if late:
                s.text(x1 + 10, y + 3, f"at {fault.at(alarm):.1%}", "uib", RED)
                s.text(x1 + 10, y + 17, f"after {alarm - 300:.0f} s", "small")
            elif t >= 1199:
                s.text(x1 + 10, y + 10, "no alarm", "ui", INK)
        frames.append(s)
    save(frames, "race", 110)


# loop -----------------------------------------------------------------------------------------------------------------
AIR, FUEL, STEEL = (60, 130, 230), (240, 170, 30), (150, 150, 150)


def dots(s: Screen, path: list[tuple[int, int]], phase: float, gap: float, colour, size: int = 3) -> None:
    """Points that move along a line. phase and gap in pixels."""
    points = np.array(path, float)
    lengths = np.hypot(*np.diff(points, axis=0).T)
    at = np.r_[0, np.cumsum(lengths)]
    for d in np.arange(phase % gap, at[-1], gap):
        x, y = (np.interp(d, at, points[:, k]) for k in (0, 1))
        s.d.rectangle(
            [round(x) - size // 2, round(y) - size // 2, round(x) + size // 2, round(y) + size // 2], fill=colour
        )


def pipe(s: Screen, x0: int, x1: int, y: int, h: int) -> None:
    s.rect(Box(x0, y, x1 - x0, h), (232, 236, 240))
    for yy in (y - 3, y - 2, y - 1, y + h, y + h + 1, y + h + 2):
        s.d.line([(x0, yy), (x1 - 1, yy)], fill=STEEL)


def arrow(s: Screen, path: list[tuple[int, int]], colour) -> None:
    s.d.line(path, fill=colour, width=2)
    (x0, y0), (x, y) = path[-2:]
    dx, dy = np.sign(x - x0), np.sign(y - y0)
    for k in range(5):
        a = (x - dx * k - dy * k, y - dy * k - dx * k)
        b = (x - dx * k + dy * k, y - dy * k + dx * k)
        s.d.line([a, b], fill=colour)


def reading(s: Screen, x: int, y: int, w: int, label: str, value: str, colour=GREEN) -> None:
    b = Box(x, y, w, 22)
    s.sunken(b, BLACK)
    s.text(b.r - 6, b.y + 5, value, "monob", colour, anchor="ra")
    s.text(x, y - 15, label, "ui")


def loop() -> None:
    """Air 10 g/s all the time, the sensor drifts to 80 %. Drawn from two formulas: fuel = reading * (1 + trim) / 14.7,
    and the trim runs after the mixture."""
    w, h, fps = 760, 306, 12
    base = Screen(w, h)
    title = "Why the reading of the sensor looks innocent"
    c = base.window(6, 6, w - 12, h - 12, title, "scope", status=["drawn from formulas", "air 10 g/s all the time"])
    y, frames, trim, way = c.y + 112, [], 0.0, np.zeros(3)
    n = 11 * fps
    for i in range(n):
        t = i / fps
        error = 0.20 * float(np.clip((t - 1.5) / 5.0, 0, 1))
        says = 10 * (1 - error)
        ratio = 1 / ((1 - error) * (1 + trim))
        trim += (1 / (1 - error) - 1 - trim) / (0.8 * fps)
        fuel = says * (1 + trim) / 14.7
        s = base.copy()
        pipe(s, c.x + 14, c.x + 306, y, 34)
        pipe(s, c.x + 432, c.r - 14, y, 34)
        way += np.array([10.0, fuel * 9, 9.0]) * 0.55
        for k, off in enumerate((7, 17, 27)):
            dots(s, [(c.x + 16, y + off), (c.x + 304, y + off)], way[0] + 11 * k, 26, AIR)
            dots(s, [(c.x + 434, y + off), (c.r - 16, y + off)], way[2] + 11 * k, 26, (170, 150, 150))
        s.raised(Box(c.x + 118, y - 14, 26, 46))  # the sensor sits in the pipe
        s.rect(Box(c.x + 126, y + 6, 10, 22), GOLD if error else GREEN)
        engine = Box(c.x + 306, y - 34, 126, 92)
        s.raised(engine)
        lift = round(13 + 11 * np.sin(t * 9))
        for k in range(2):  # two of the four pistons
            x = engine.x + 14 + k * 54
            s.sunken(Box(x, engine.y + 10, 44, 72), (250, 250, 250))
            up = lift if k == 0 else 26 - lift
            s.rect(Box(x + 3, engine.y + 34 + up, 38, 16), STEEL)
            s.rect(Box(x + 19, engine.y + 50 + up, 6, max(1, 30 - up)), STEEL)
        dots(s, [(c.x + 320, y - 76), (c.x + 320, y - 28)], way[1], 60 / max(fuel * 9, 1), FUEL, 5)
        unit = Box(c.x + 236, c.y + 10, 268, 40)
        s.raised(unit)
        s.icon("bcm", unit.x + 4, unit.y + 4, 32)
        s.text(unit.x + 42, unit.y + 5, "control unit", "uib")
        s.text(unit.x + 42, unit.y + 20, "fuel = reading x (1 + trim) / 14.7", "ui")
        arrow(s, [(c.x + 131, y - 16), (c.x + 131, c.y + 30), (c.x + 234, c.y + 30)], NAVY)
        arrow(s, [(c.x + 610, y - 16), (c.x + 610, c.y + 30), (c.x + 506, c.y + 30)], NAVY)
        lean = ratio > 1.004
        s.raised(Box(c.x + 598, y - 14, 26, 32))
        s.rect(Box(c.x + 606, y - 6, 10, 20), RED if lean else GREEN)
        s.text(c.x + 632, y - 36, "exhaust:", "ui")
        s.text(c.x + 632, y - 21, "too lean" if lean else "correct", "uib", RED if lean else (0, 110, 40))
        low = y + 78
        reading(s, c.x + 14, low, 116, "air, really", "10.0 g/s")
        reading(s, c.x + 144, low, 130, "the sensor says", f"{says:4.1f} g/s", GOLD if error > 0.001 else GREEN)
        reading(s, c.x + 306, low, 126, "fuel", f"{fuel:4.2f} g/s")
        reading(s, c.x + 446, low, 120, "fuel trim", f"{100 * trim:+4.0f} %", RED if trim > 0.09 else GREEN)
        reading(s, c.x + 580, low, 146, "mixture, 1 is right", f"{ratio:4.2f}", RED if lean else GREEN)
        if t < 1.5:
            line = "The sensor counts the air, the control unit adds the fuel for it."
        elif t < 7:
            line = "The sensor reads too little. The exhaust is lean, so the control unit adds fuel on its own."
        else:
            line = "8 g/s is a normal reading, only a slower drive. The trim of +25 % is not normal at any speed."
        s.text(c.x + 14, low + 33, line, "ui", NAVY)
        frames.append(s)
    save(frames, "loop", [1000 // fps] * (n - 1) + [2500])


# parts of the talk of 2025 --------------------------------------------------------------------------------------------
DROP = 0.7  # V at a silicon diode that conducts


def diode(s: Screen, x0: int, y0: int, x1: int, y1: int, on: bool) -> None:
    """Symbol in the middle of a slanted line. The arrow points along the line."""
    colour = RED if on else BLACK
    s.d.line([(x0, y0), (x1, y1)], fill=colour, width=2 if on else 1)
    direction = np.array([x1 - x0, y1 - y0], float)
    direction /= np.hypot(*direction)
    side = np.array([-direction[1], direction[0]])
    middle = np.array([(x0 + x1) / 2, (y0 + y1) / 2])
    tip, back = middle + 7 * direction, middle - 7 * direction
    corners = [tuple(np.rint(p)) for p in (tip, back + 8 * side, back - 8 * side)]
    s.d.polygon(corners, fill=colour)
    s.d.line([tuple(np.rint(tip + 8 * side)), tuple(np.rint(tip - 8 * side))], fill=colour, width=2)


def parts() -> None:
    w, h, fps, n = 760, 330, 12, 96
    base = Screen(w, h)
    left = base.window(6, 6, 372, h - 12, "Four diodes: alternating current becomes direct", "wave",
                       status=["12 V, 0.7 V lost at each diode"])  # fmt: skip
    right = base.window(384, 6, 370, h - 12, "A transistor: a small voltage switches a lamp", "lamp",
                        status=["the share of the time makes the brightness"])  # fmt: skip
    t = np.arange(n) / fps
    volt = 12 * np.sin(2 * np.pi * t / 4)
    out = np.maximum(np.abs(volt) - 2 * DROP, 0)
    share = np.repeat([0.25, 0.75], n // 2)
    gate = (t % 0.5) / 0.5 < share
    frames = []
    for i in range(n):
        s = base.copy()
        # bridge: a = left corner, b = right corner, top = plus, bottom = minus
        cx, cy, r = left.x + 170, left.y + 84, 58
        a, b, top, bottom = (cx - r, cy), (cx + r, cy), (cx, cy - r), (cx, cy + r)
        plus = volt[i] > 0
        on = out[i] > 0
        diode(s, *a, *top, on and plus)
        diode(s, *b, *top, on and not plus)
        diode(s, *bottom, *a, on and not plus)
        diode(s, *bottom, *b, on and plus)
        src = (left.x + 40, cy)
        s.d.ellipse([src[0] - 20, cy - 20, src[0] + 20, cy + 20], outline=BLACK, fill=WHITE)
        wave = [(src[0] - 12 + k, round(cy - 8 * np.sin(k / 24 * 2 * np.pi))) for k in range(25)]
        s.d.line(wave, fill=BLUE, width=2)
        one = [(src[0], cy - 20), (src[0], cy - 72), (cx - r - 10, cy - 72), (cx - r - 10, cy), a]
        two = [(src[0], cy + 20), (src[0], cy + 72), (cx + r + 12, cy + 72), (cx + r + 12, cy), b]
        load = [top, (left.r - 34, top[1]), (left.r - 34, bottom[1]), bottom]
        for path in (one, two, load):
            s.d.line(path, fill=BLACK)
        s.rect(Box(left.r - 41, cy - 24, 15, 48), WHITE)
        s.d.rectangle([left.r - 41, cy - 24, left.r - 27, cy + 24], outline=BLACK)
        if on:
            forward = [*one, top, *load[1:], b, *two[::-1][1:]]
            backward = [*two, top, *load[1:], a, *one[::-1][1:]]
            dots(s, forward if plus else backward, i * 9.0, 30, RED, 5)
        scope = Box(left.x + 8, left.b - 104, left.w - 16, 96)
        s.scope_grid(scope, 8, 4)
        s.d.line([(scope.x, scope.y + 48), (scope.r, scope.y + 48)], fill=(40, 100, 110))
        k = i + 1
        cut = Box(scope.x, scope.y, max(2, scope.w * k // n), scope.h)
        if k > 1:
            s.plot(cut, volt[:k], (110, 180, 255), -14, 14)
            s.plot(cut, out[:k], GOLD, -14, 14, 2)
        s.text(scope.x + 6, scope.b - 16, "in", "ui", (110, 180, 255))
        s.text(scope.x + 26, scope.b - 16, f"out {out[i]:4.1f} V", "ui", GOLD)
        # switch
        lit = bool(gate[i])
        x, y = right.x + 208, right.y
        s.text(x - 60, y + 10, "+12 V", "uib")
        s.d.line([(x, y + 16), (x, y + 34)], fill=RED if lit else BLACK, width=2)
        glow = round(255 * share[i])
        s.d.ellipse(
            [x - 22, y + 34, x + 22, y + 78],
            fill=(255, 255 - (255 - 225) * lit, 255 - glow * lit),
            outline=BLACK,
            width=2,
        )
        s.d.line([(x - 15, y + 41), (x + 15, y + 71)], fill=BLACK)
        s.d.line([(x + 15, y + 41), (x - 15, y + 71)], fill=BLACK)
        ink = RED if lit else BLACK
        s.d.line([(x, y + 78), (x, y + 104), (x - 14, y + 104)], fill=ink, width=2)
        s.d.line([(x - 14, y + 98), (x - 14, y + 136)], fill=BLACK, width=3)
        s.d.line([(x - 14, y + 130), (x, y + 130), (x, y + 150)], fill=ink, width=2)
        s.d.line([(x - 21, y + 100), (x - 21, y + 134)], fill=BLUE if lit else BLACK, width=2)
        s.d.line([(x - 21, y + 117), (x - 92, y + 117)], fill=BLUE if lit else BLACK, width=2)
        for q in range(3):
            s.d.line([(x - 12 + 4 * q, y + 151 + 4 * q), (x + 12 - 4 * q, y + 151 + 4 * q)], fill=BLACK, width=2)
        reading(s, right.x + 14, y + 106, 88, "gate", "10 V" if lit else " 0 V", (110, 180, 255))
        reading(s, right.x + 262, y + 46, 88, "lamp", "on" if lit else "off", GOLD if lit else GREEN)
        s.text(right.x + 262, y + 74, f"{share[i]:.0%} of the time", "ui")
        if lit:
            dots(s, [(x, y + 16), (x, y + 34)], i * 5.0, 12, RED, 3)
            dots(
                s,
                [(x, y + 78), (x, y + 104), (x - 9, y + 104), (x - 9, y + 130), (x, y + 130), (x, y + 150)],
                i * 5.0,
                14,
                RED,
                3,
            )
        scope = Box(right.x + 8, right.b - 84, right.w - 16, 76)
        s.scope_grid(scope, 8, 4)
        width = scope.w / n
        for q in range(i + 1):
            x0 = scope.x + round(q * width)
            x1 = scope.x + round((q + 1) * width)
            level = scope.y + (14 if gate[q] else 60)
            s.d.line([(x0, level), (x1, level)], fill=(110, 180, 255), width=2)
            if q and gate[q] != gate[q - 1]:
                s.d.line([(x0, scope.y + 14), (x0, scope.y + 60)], fill=(110, 180, 255), width=2)
        frames.append(s)
    save(frames, "parts", 1000 // fps)


FILMS = {"banner": banner, "race": race, "loop": loop, "parts": parts}


def main(table: dict) -> None:
    """Draws the pictures named on the command line, or all of the table."""
    names = sys.argv[1:]
    if "--films" in names:
        k = names.index("--films")
        MP4.append(Path(names[k + 1]))
        del names[k : k + 2]
    for name in names or table:
        table[name]()


if __name__ == "__main__":
    main(FILMS)
