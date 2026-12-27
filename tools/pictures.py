"""Draws the pictures that do not come from the simulation in motion: tree of the parameters, levels, sensors of a car,
cards, photos in windows, and two charts from results.json.

    python tools/pictures.py                 # all
    python tools/pictures.py charts photos   # some
    python tools/pictures.py sensors --films out   # the film also as mp4 (needs ffmpeg)
"""

from __future__ import annotations

import numpy as np
from films import AIR, OUT, RESULTS, ROOT, STEEL, diode, dots, main, save, wrap
from okna import BLACK, BLUE, GOLD, GREEN, NAVY, RED, SCOPE, TEAL, WHITE, Box, Screen
from ostre import Ostry, kadr
from PIL import Image
from wykres import okno, plt

from obd_read.detect import PARTS
from obd_read.engine import FULL

GLASS, BODY = (170, 214, 240), (178, 34, 44)
EN, PL = "en", "pl"


def png(s: Screen, name: str) -> None:
    s.save(OUT / f"{name}.png")
    print(name, (s.w * 2, s.h * 2), f"{(OUT / f'{name}.png').stat().st_size / 1000:.0f} kB")


# parameters -----------------------------------------------------------------------------------------------------------
TREE = {
    EN: ("Operating parameters of a car, seven questions", [
        ("What is it used for?", "basic, auxiliary", "brake pressure, cabin temperature"),
        ("Does it change in time?", "constant, variable", "compression ratio, engine speed"),
        ("How is its value meant?", "nominal, limit", "2.2 bar in the tyre, at least 1.6 mm of tread"),
        ("How urgent is it?", "critical, not critical", "oil pressure, washer fluid"),
        ("What is measured?", "physical, chemical, electrical", "temperature, oxygen in the exhaust, voltage"),
        ("Does it touch the environment?", "emissions, waste", "NOx, used oil"),
        ("Can it be measured directly?", "direct, indirect", "coolant temperature, fuel trim"),
    ], ["classes: paper of 2024", "examples: added in December 2026"]),
    PL: ("Parametry eksploatacyjne samochodu, siedem pytań", [
        ("Do czego służy?", "podstawowy, pomocniczy", "ciśnienie w hamulcach, temperatura w kabinie"),
        ("Czy zmienia się w czasie?", "stały, zmienny", "stopień sprężania, prędkość obrotowa"),
        ("Co oznacza jego wartość?", "nominalna, graniczna", "2,2 bar w oponie, co najmniej 1,6 mm bieżnika"),
        ("Jak jest pilny?", "krytyczny, niekrytyczny", "ciśnienie oleju, płyn do spryskiwaczy"),
        ("Co się mierzy?", "fizyczny, chemiczny, elektryczny", "temperatura, tlen w spalinach, napięcie"),
        ("Czy dotyczy środowiska?", "emisja, odpady", "NOx, zużyty olej"),
        ("Czy da się zmierzyć wprost?", "bezpośredni, pośredni", "temperatura cieczy, korekta paliwa"),
    ], ["podział: praca z 2024 roku", "przykłady: dodane w grudniu 2026"]),
}  # fmt: skip


def parameters() -> None:
    for lang, (title, rows, status) in TREE.items():
        s = Screen(760, 292)
        c = s.window(6, 6, 748, 280, title, "folder", status=status)
        page = Box(c.x, c.y, c.w, c.h)
        s.sunken(page, WHITE)
        x, y = page.x + 10, page.y + 8
        s.icon("folder", x, y, 16)
        s.text(x + 22, y + 2, "car" if lang == EN else "samochód", "uib")
        for i, (question, classes, example) in enumerate(rows):
            yy = y + 26 + i * 28
            for q in range(y + 18 if i == 0 else yy - 20, yy + 8, 2):
                s.d.point((x + 8, q), fill=BLACK)
            for q in range(x + 8, x + 24, 2):
                s.d.point((q, yy + 8), fill=BLACK)
            s.icon("folder", x + 26, yy, 16)
            s.text(x + 48, yy + 2, question, "ui")
            s.text(x + 236, yy + 2, classes, "uib", NAVY)
            s.text(x + 436, yy + 2, example, "ui", (84, 84, 84))
        png(s, f"parameters.{lang}")


# levels of automation -------------------------------------------------------------------------------------------------
LEVELS = {
    EN: ("Levels of driving automation, SAE J3016", ["none", "assistance", "partial", "conditional", "high", "full"],
         ["steers, brakes", "watches the road", "helps when it fails", "where"],
         ["everywhere", "everywhere", "everywhere", "some roads", "some places", "everywhere"], "driver", "system",
         "Between 2 and 3 the duty to watch the road goes from the driver to the car."),
    PL: ("Poziomy automatyzacji jazdy, SAE J3016",
         ["brak", "wspomaganie", "częściowa", "warunkowa", "wysoka", "pełna"],
         ["kieruje, hamuje", "obserwuje drogę", "ratuje przy awarii", "gdzie"],
         ["wszędzie", "wszędzie", "wszędzie", "wybrane drogi", "wybrane miejsca", "wszędzie"], "kierowca", "system",
         "Między 2 i 3 obowiązek obserwowania drogi przechodzi z kierowcy na samochód."),
}  # fmt: skip
WHO = [("d", "ds", "s", "s", "s", "s"), ("d", "d", "d", "s", "s", "s"), ("d", "d", "d", "d", "s", "s")]


def levels() -> None:
    for lang, (title, names, rows, places, driver, system, line) in LEVELS.items():
        s = Screen(760, 318)
        c = s.window(6, 6, 748, 306, title, "bcm", status=[line])
        x0, step = c.x + 132, 100
        for k, name in enumerate(names):
            b = Box(x0 + k * step, c.y + 6, step - 6, 48)
            s.button(b, "", pressed=k == 3)
            s.text(b.x + b.w // 2, b.y + 3, str(k), "h2", NAVY, anchor="ma")
            s.text(b.x + b.w // 2, b.y + 29, name, "ui", anchor="ma")
        for i, row in enumerate(rows):
            y = c.y + 60 + i * 50
            s.text(c.x + 10, y + 14, row, "uib")
            for k in range(6):
                b = Box(x0 + k * step, y, step - 6, 44)
                if i == 3:
                    s.status(b, "")
                    s.text(b.x + b.w // 2, b.y + 15, places[k], "small", anchor="ma")
                    continue
                who = WHO[i][k]
                s.sunken(b, (255, 243, 205) if who == "d" else (206, 226, 250) if who == "s" else WHITE)
                icons = {"d": ["user"], "s": ["computer"], "ds": ["user", "computer"]}[who]
                left = b.x + (b.w - 34 * len(icons)) // 2
                for q, icon in enumerate(icons):
                    s.icon(icon, left + 34 * q, b.y + 6, 32)
        s.icon("user", c.x + 10, c.y + 8, 16)
        s.text(c.x + 30, c.y + 10, driver, "ui")
        s.icon("computer", c.x + 10, c.y + 28, 16)
        s.text(c.x + 30, c.y + 30, system, "ui")
        png(s, f"levels.{lang}")


# sensors of an intelligent car ----------------------------------------------------------------------------------------
SENSES = {
    EN: ("What an intelligent car measures with", "good at", "weak at", [
        ("Cameras", "signs, lines, lights, people", "low sun, dirt, darkness"),
        ("Radar", "distance and speed, also in fog", "coarse picture, reflections"),
        ("Lidar", "exact shape in three dimensions", "price, weather, much data"),
        ("Ultrasound", "cheap, good for parking", "a few metres only"),
        ("GNSS and IMU", "where the car is", "tunnels, streets between high houses"),
        ("Control units", "state of the car itself, trouble codes", "the data have to be interpreted"),
        ("V2X", "what is behind the corner", "needs others who send"),
    ]),
    PL: ("Czym mierzy inteligentny samochód", "dobre strony", "słabe strony", [
        ("Kamery", "znaki, linie, światła, ludzie", "niskie słońce, brud, ciemność"),
        ("Radar", "odległość i prędkość, także we mgle", "mało szczegółów, odbicia"),
        ("Lidar", "dokładny kształt w trzech wymiarach", "cena, pogoda, dużo danych"),
        ("Ultradźwięki", "tanie, dobre do parkowania", "tylko kilka metrów"),
        ("GNSS i IMU", "położenie samochodu", "tunele, ulice między wysokimi domami"),
        ("Moduły pokładowe", "stan samego auta, kody usterek", "dane trzeba umieć odczytać"),
        ("V2X", "to, co jest za rogiem", "potrzebuje innych, którzy nadają"),
    ]),
}  # fmt: skip


def car(s: Screen, x: int, y: int) -> None:
    """Side view, 190 x 62, front to the right, y is the road."""
    outline = [(0, 18), (2, 36), (40, 40), (62, 62), (118, 62), (144, 40), (182, 34), (190, 22), (189, 12), (2, 12)]
    s.d.polygon([(x + a, y - b) for a, b in outline], fill=BODY, outline=BLACK)
    s.d.polygon([(x + 48, y - 41), (x + 66, y - 58), (x + 88, y - 58), (x + 88, y - 41)], fill=GLASS, outline=BLACK)
    s.d.polygon([(x + 93, y - 58), (x + 116, y - 58), (x + 136, y - 41), (x + 93, y - 41)], fill=GLASS, outline=BLACK)
    s.d.line([(x + 90, y - 41), (x + 90, y - 14)], fill=BLACK)
    s.rect(Box(x + 180, y - 30, 8, 6), (255, 240, 150))
    s.rect(Box(x + 1, y - 32, 5, 8), (255, 90, 90))
    for wx in (x + 40, x + 148):
        s.d.ellipse([wx - 15, y - 28, wx + 15, y + 2], fill=(30, 30, 30))
        s.d.ellipse([wx - 7, y - 20, wx + 7, y - 6], fill=STEEL)


def waves(s: Screen, x: int, y: int, phase: float, reach: int, colour, start=-35, end=35, gap=16) -> None:
    for r in np.arange(6 + phase % gap, reach, gap):
        s.d.arc([x - r, y - r, x + r, y + r], start, end, fill=colour, width=2)


def sense(s: Screen, k: int, x: int, y: int, i: int, goal: int) -> None:
    """What sensor k does, frame i. (x, y) is the car, goal the place of the person in front of it."""
    if k == 0:
        s.d.polygon([(x + 122, y - 58), (goal + 30, y - 100), (goal + 30, y - 4)], outline=GOLD)
        for q in range(0, 100, 6):
            s.d.point([(x + 122 + q * 2 + (i * 3) % 12, y - 58 + round(q * 0.1))], fill=GOLD)
        s.d.rectangle([goal - 12, y - 48, goal + 14, y + 1], outline=GOLD, width=2)
    elif k == 1:
        waves(s, x + 190, y - 24, i * 5, goal - x - 180, BLUE, -28, 28)
    elif k == 2:
        s.raised(Box(x + 84, y - 70, 14, 8))
        for q in range(9):
            a = np.radians(-14 + q * 5 + (i * 3) % 5)
            s.d.line(
                [(x + 98, y - 67), (x + 98 + 250 * np.cos(a), min(y, y - 67 + 250 * np.sin(a)))], fill=(200, 40, 160)
            )
    elif k == 3:
        waves(s, x + 188, y - 16, i * 3, 40, (0, 120, 60), -50, 50, 10)
        waves(s, x + 2, y - 16, i * 3, 40, (0, 120, 60), 130, 230, 10)
    elif k == 4:
        for q in (0, 1, 2):
            sx = x - 30 + 130 * q
            s.rect(Box(sx - 4, y - 128, 8, 8), STEEL)
            s.rect(Box(sx - 14, y - 127, 8, 5), BLUE)
            s.rect(Box(sx + 6, y - 127, 8, 5), BLUE)
            dots(s, [(sx, y - 118), (x + 76, y - 64)], i * 5.0, 12, NAVY, 3)
    elif k == 5:
        spots = [(x + 160, y - 28), (x + 116, y - 24), (x + 70, y - 24), (x + 20, y - 26)]
        s.d.line(spots, fill=GREEN, width=2)
        dots(s, spots, i * 4.0, 18, WHITE, 3)
        for bx, by in spots:
            s.rect(Box(bx - 6, by - 5, 12, 10), BLACK)
            s.rect(Box(bx - 3, by - 2, 6, 4), GREEN)
    else:
        s.d.line([(x + 66, y - 62), (x + 60, y - 76)], fill=BLACK, width=2)
        waves(s, x + 60, y - 78, i * 4, 46, TEAL, 200, 340, 12)
        s.rect(Box(goal + 62, y - 84, 4, 84), STEEL)
        s.rect(Box(goal + 54, y - 112, 20, 32), BLACK)
        for q, colour in enumerate((RED, (60, 50, 0), (0, 50, 0))):
            s.d.ellipse([goal + 60, y - 110 + 10 * q, goal + 68, y - 102 + 10 * q], fill=colour)
        waves(s, goal + 64, y - 112, i * 4, 40, TEAL, 200, 340, 12)


def sensors() -> None:
    n = 14
    for lang, (title, good, weak, rows) in SENSES.items():
        frames, source = [], "paper of 2026, table 2" if lang == EN else "referat z 2026 roku, tabela 2"
        for k, (name, plus, minus) in enumerate(rows):
            for i in range(n):
                s = Screen(760, 292)
                c = s.window(6, 6, 748, 280, title, "bcm", status=[source])
                scene = Box(c.x + 160, c.y + 2, c.w - 164, 178)
                s.sunken(scene, (206, 232, 246))
                road = scene.b - 30
                s.rect(Box(scene.x + 2, road, scene.w - 4, 28), (110, 110, 110))
                for q in range(scene.x + 8 - (i * 6) % 40 + 40, scene.r - 26, 40):
                    s.rect(Box(q, road + 14, 20, 3), WHITE)
                x, goal = scene.x + 60, scene.x + 420
                car(s, x, road)
                s.d.ellipse([goal - 5, road - 44, goal + 5, road - 34], fill=(240, 200, 160), outline=BLACK)  # a person
                s.rect(Box(goal - 5, road - 33, 11, 18), NAVY)
                s.d.line([(goal - 2, road - 15), (goal - 4, road)], fill=BLACK, width=2)
                s.d.line([(goal + 3, road - 15), (goal + 6, road)], fill=BLACK, width=2)
                before = s.im.copy()
                sense(s, k, x, road, i, goal)
                inside = (scene.x + 2, scene.y + 2, scene.r - 2, scene.b - 2)  # nothing is drawn outside the picture
                before.paste(s.im.crop(inside), inside[:2])
                s.im.paste(before)
                for q, (other, _, _) in enumerate(rows):
                    s.button(Box(c.x + 4, c.y + 2 + q * 26, 148, 24), other, "uib" if q == k else "ui", pressed=q == k)
                y = scene.b + 8
                s.text(c.x + 10, y + 3, name, "leadb", NAVY)
                s.text(c.x + 160, y + 1, good + ":", "uib")
                s.text(c.x + 250, y + 1, plus, "ui")
                s.text(c.x + 160, y + 21, weak + ":", "uib")
                s.text(c.x + 250, y + 21, minus, "ui")
                frames.append(s)
        save(frames, f"sensors.{lang}", 140)


# cards ----------------------------------------------------------------------------------------------------------------
def small_race(s: Screen, b: Box) -> None:
    s.rect(b, SCOPE)
    for i, first in enumerate((0.42, 0.50, 0.78, 2.0)):
        y = b.y + 6 + i * 17
        for q in range(b.w - 12):
            part = q / (b.w - 12)
            tall = max(1, round(12 * min(1, part / min(first, 1.6) * (0.9 if first < 1 else 0.6))))
            s.d.line([(b.x + 6 + q, y + 13 - tall), (b.x + 6 + q, y + 13)], fill=RED if part > first else GREEN)


def small_diode(s: Screen, b: Box) -> None:
    s.rect(b, WHITE)
    y = b.y + b.h // 2
    diode(s, b.x + 16, y, b.x + 86, y, True)
    s.plot(Box(b.x + 100, b.y + 10, b.w - 112, b.h - 20), np.sin(np.linspace(0, 4 * np.pi, 120)), AIR, -1, 1)
    s.plot(Box(b.x + 100, b.y + 10, b.w - 112, b.h - 20), np.abs(np.sin(np.linspace(0, 4 * np.pi, 120))), RED, -1, 1, 2)


def small_car(s: Screen, b: Box) -> None:
    s.rect(b, (206, 232, 246))
    s.rect(Box(b.x, b.b - 8, b.w, 8), (110, 110, 110))
    car(s, b.x + 10, b.b - 7)
    waves(s, b.x + 200, b.b - 31, 4, 46, BLUE)


CARDS = {
    "card_2024": ("paper_2024.txt", "notepad", small_race, "Operating parameters of cars",
                  "How to sort the values of a car, and which errors they have.", "May 2024, with Oleh Salo"),
    "card_2025": ("talk_2025.ppt", "slides", small_diode, "Semiconductor parts",
                  "What a diode, a transistor, a thyristor and an IGBT do.", "November 2025, talk at a seminar"),
    "card_2026": ("paper_2026.txt", "bcm", small_car, "Intelligent cars",
                  "Sensors, levels of automation, diagnostics, law. 44 sources.", "May 2026, with Illia Lipsha"),
}  # fmt: skip


def cards() -> None:
    for name, (title, icon, draw, heading, text, status) in CARDS.items():
        s = Screen(276, 206)
        c = s.window(4, 4, 268, 198, title, icon, status=[status])
        b = Box(c.x + 4, c.y + 3, c.w - 8, 76)
        s.sunken(b, WHITE)
        draw(s, b.pad(2))
        s.text(c.x + 8, b.b + 6, heading, "leadb", NAVY)
        s.lines(c.x + 8, b.b + 27, wrap(s, text, c.w - 16))
        png(s, name)


# photos ---------------------------------------------------------------------------------------------------------------
def photos() -> None:
    """The three photos at their own size: 2 pixels of the picture are one unit."""
    folder = ROOT / "docs" / "photos"
    s = Ostry(738, 384)
    places = [
        ("tester_topology", 251, 10, 316, 296, "tester_ford.jpg", "a tester shows the control units of a Ford", 0.5),
        ("oscilloscope_engine_bay", 10, 22, 226, 300, "engine_bay.jpg", "oscilloscope in the engine bay", 0.55),
        ("wiring_check", 572, 30, 144, 288, "wiring.jpg", "work on the wiring", 0.5),
    ]
    for file, x, y, w, h, title, status, cy in places:
        c = s.window(x, y, w + 12, h + 52, title, "camera_photo", active=file.startswith("osc"), status=[status])
        s.foto(Box(c.x + 2, c.y + 2, w, h), kadr(Image.open(folder / f"{file}.webp"), w, h, 0.5, cy))
    path = OUT / "photo_workshop.webp"
    Image.fromarray(s.gotowa()).save(path, quality=88, method=6)
    print("photo_workshop", (s.w * 2, s.h * 2), f"{path.stat().st_size / 1000:.0f} kB")


def prive() -> None:
    """The student group at a car fair, photo of the faculty."""
    s = Ostry(330, 288)
    c = s.window(
        8, 8, 314, 272, "car_fair_2023.jpg", "camera_photo", status=["Photo: PRIvE, WEiI Politechnika Lubelska"]
    )
    photo = Image.open(ROOT / "docs" / "photos" / "prive_car_fair_2023.webp")
    s.foto(Box(c.x + 5, c.y + 2, 296, 221), kadr(photo, 296, 221))
    path = OUT / "prive_2023.webp"
    Image.fromarray(s.gotowa()).save(path, quality=90, method=6)
    print("prive_2023", (s.w * 2, s.h * 2), f"{path.stat().st_size / 1000:.0f} kB")


# charts ---------------------------------------------------------------------------------------------------------------
def charts() -> None:
    old = {k: RESULTS[k]["faults"]["maf"]["sizes"] for k in ("old_other_cars", "old_same_car")}
    names = [
        ("maf", "Air flow, the sensor itself"),
        ("load", "Calculated engine load"),
        ("ltft", "Long term fuel trim"),
        ("trim", "Both fuel trims together"),
        ("balance", "Air flow, measured / calculated"),
    ]
    fig, ax = plt.subplots(figsize=(8.2, 3.5))
    kinds = [
        ("old_same_car", "#000080", "o", "compared with the same car when it was healthy"),
        ("old_other_cars", "#d02020", "s", "compared with other cars of the model"),
    ]
    smallest = 100 * PARTS[0] * FULL["maf"]
    for y, (key, _) in enumerate(names):
        ax.plot([100 * old[k][key] for k in old], [y, y], color="#b0b0b0", lw=3, zorder=1)
        for group, colour, marker, label in kinds:
            value = 100 * old[group][key]
            ax.scatter(value, y, s=95, color=colour, marker=marker, zorder=2, label=label if y == 0 else None)
            text = f"{value:.1f}" + (" or less" if value <= smallest else "")
            ax.annotate(text, (value, y), (0, 9), textcoords="offset points", ha="center", fontsize=9, color=colour)
    ax.set_yticks(range(len(names)), [n for _, n in names])
    ax.set_ylim(-0.5, len(names) - 0.3)
    ax.set_xlim(0, 16)
    ax.set_xlabel("smallest error of the air flow sensor that the value shows, %")
    ax.set_title("An old fault shows up in the fuel trims at half the error")
    ax.legend(loc="upper right", fontsize=8.5)
    status = ["simulated, 12 cars for each size of the fault", "left is better"]
    print("sizes", okno(fig, OUT / "sizes.png", "old_fault.csv", "chart", status=status))

    pattern = RESULTS["pattern"]
    fig, ax = plt.subplots(figsize=(8.2, 3.1))
    groups = [
        ("none", "healthy car"),
        ("maf", "air flow sensor reads 20 % too little"),
        ("leak", "hose leaks 0.5 g/s of air"),
    ]
    places = [("idle", "#008080", "engine idles"), ("much_air", "#f2b233", "more than 15 g/s of air")]
    for i, (kind, _) in enumerate(groups):
        for k, (place, colour, label) in enumerate(places):
            value, y = pattern[kind][place], 2 - i + 0.19 - 0.38 * k
            ax.barh(y, value, 0.34, color=colour, edgecolor="black", lw=0.6, label=label if i == 0 else None)
            text = f"{value:+.0f} %" if abs(value) > 0.5 else "0 %"
            ax.annotate(text, (max(value, 0), y), (5, 0), textcoords="offset points", va="center", fontsize=9.5)
    ax.set_yticks([2, 1, 0], [n for _, n in groups])
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlim(-3, 40)
    ax.set_xlabel("both fuel trims together, %")
    ax.set_title("Two faults, one symptom. The load tells them apart")
    ax.legend(loc="upper right", fontsize=9)
    status = ["simulated, 20 cars each"]
    print("pattern", okno(fig, OUT / "pattern.png", "sensor_or_hose.csv", "chart", status=status))


PICTURES = {f.__name__: f for f in (parameters, levels, sensors, cards, photos, prive, charts)}

if __name__ == "__main__":
    main(PICTURES)
