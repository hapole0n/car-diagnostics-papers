"""The numbers in the pages come from results.json, the links lead somewhere, the corrections changed no number."""

import importlib.util
import json
import re
from collections import Counter
from pathlib import Path

import pytest

from obd_read.engine import FULL, Fault

ROOT = Path(__file__).parents[1]
RESULTS = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))
GROWING = RESULTS["growing"]["faults"]
PAGES = sorted(p for p in ROOT.rglob("*.md") if not {"coursework", ".venv", "build", "node_modules"} & set(p.parts))
FOLDERS = {
    "2024_operating_parameters": "2024-operating-parameters",
    "2025_semiconductor_parts": "2025-semiconductor-parts",
    "2026_intelligent_cars": "2026-intelligent-cars",
}


def read(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


def english(name: str) -> str:
    """The Polish page with a decimal point instead of a comma."""
    return re.sub(r"(\d),(\d)", r"\1.\2", read(name)) if ".pl." in name else read(name)


@pytest.mark.parametrize("name", ["README.md", "README.pl.md"])
def test_table_of_the_growing_fault(name):
    text, values = english(name), GROWING["maf"]["values"]
    order = GROWING["maf"]["order"]
    assert order == ["balance", "trim", "ltft", "load", "maf"]
    rows = [line for line in text.splitlines() if re.search(r"\| \**\d+\.\d %\** \| \d\d \|$", line)]
    assert len(rows) == len(order)
    for key, row in zip(order, rows, strict=True):
        assert f"{100 * values[key]['fault_then']:.1f} %" in row
        assert row.endswith(f"| {values[key]['shown_in']} |")
    assert round(100 * values["trim"]["fault_then"]) == 9
    assert round(100 * values["maf"]["fault_then"]) == 16
    thumb = Fault("maf", FULL["maf"]).at(GROWING["maf"]["trim_above_10_percent_s"])
    assert f"{100 * thumb:.1f} %.*" in text
    others = [v["shown_in"] for k, v in values.items() if k not in (*order, "stft")]
    assert (values["stft"]["shown_in"], len(others), sum(others)) == (15, 9, 3)


@pytest.mark.parametrize("name", ["README.md", "README.pl.md"])
def test_other_faults(name):
    text = english(name)
    assert GROWING["ect"]["order"] == ["ect"]
    assert GROWING["map"]["order"] == ["balance", "map"]
    assert GROWING["o2"]["order"] == []
    assert max(v["shown_in"] for v in GROWING["o2"]["values"].values()) == 13
    assert f"{GROWING['ect']['values']['ect']['fault_then']:.1f} °C" in text
    for key in ("balance", "map"):
        assert f"{GROWING['map']['values'][key]['fault_then']:.1f} kPa" in text
    leak = GROWING["leak"]["values"]
    early = sorted((v["median_s"], v["fault_then"]) for v in leak.values() if v["median_s"])[:6]
    assert early[-1][0] - early[0][0] <= 30
    assert f"{early[0][1]:.2f} g/s" in text


@pytest.mark.parametrize("name", ["README.md", "README.pl.md"])
def test_old_fault_and_false_alarms(name):
    text = english(name)
    same, other = (RESULTS[k]["faults"]["maf"]["sizes"] for k in ("old_same_car", "old_other_cars"))
    assert f"{100 * same['ltft']:.1f} %" in text
    assert f"{100 * other['ltft']:.1f} %" in text
    assert same["maf"] > 3 * same["ltft"]
    assert 1.8 < other["maf"] / other["trim"] < 2.4  # "about half the error"
    false = RESULTS["growing"]["false_alarms"]
    assert (sum(false.values()), len(false) * RESULTS["growing"]["healthy"], false["throttle"]) == (10, 900, 5)


@pytest.mark.parametrize("name", ["README.md", "README.pl.md"])
def test_table_of_the_assumptions(name):
    text = english(name)
    keys = ("balance", "trim", "ltft", "stft", "load", "maf")
    last = 0
    for row in RESULTS["assumptions"].values():
        cells = ["-" if row[k] is None else f"{100 * row[k]:.1f}" for k in keys]
        found = [k for k in keys if row[k] is not None]
        first = keys.index(min(found, key=row.get))
        cells[first] = f"**{cells[first]}**"
        assert " | ".join(cells) in text
        last += max(found, key=row.get) == "maf"
        assert row["maf"] is None or max(found, key=row.get) == "maf"
    assert last == 7
    assert f"{100 * RESULTS['assumptions']['first version of the model']['stft']:.1f} %. |" in text


def test_sensor_or_hose():
    found = RESULTS["pattern"]
    text = read("papers/2026-intelligent-cars/text.pl.md")
    assert f"{found['maf']['idle']:.0f} % i {found['leak']['idle']:.0f} %" in text
    assert f"{found['maf']['much_air']:.0f} % i {found['leak']['much_air']:.0f} %" in text


def test_averaging_in_the_pages():
    rows = {r["n"]: r for r in RESULTS["averaging"]}
    for name in ("README.md", "README.pl.md", "text.pl.md"):
        text = re.sub(r"(\d),(\d)", r"\1.\2", read(f"papers/2024-operating-parameters/{name}"))
        assert f"{rows[1]['random']:.2f}" in text
        assert f"{rows[100]['random']:.3f} g/s" in text
        assert f"{rows[100]['drift']:.1f} g/s" in text


def test_bridge_loses_two_diodes():
    for name in ("README.md", "README.pl.md", "text.pl.md"):
        text = re.sub(r"(\d),(\d)", r"\1.\2", read(f"papers/2025-semiconductor-parts/{name}"))
        assert "6.4 V" in text
        assert f"{100 * 1.4 / 6.4:.0f} %" in text


def test_twenty_notes():
    counts = [read(f"papers/{folder}/text.pl.md").count("**Uwaga, grudzień 2026.**") for folder in FOLDERS.values()]
    assert sum(counts) == 20
    assert "20 notes" in read("README.md")
    assert "20 uwag" in read("README.pl.md")


@pytest.mark.parametrize(("old", "folder"), FOLDERS.items())
def test_corrections_changed_no_number(old, folder):
    """Without notes and pictures the reading version has the same numbers as the original, in the same quantity."""
    lines = read(f"papers/{folder}/text.pl.md").splitlines()
    now = "\n".join(x for x in lines if not x.startswith((">", "![", "*Rysunek nowy", "[Strona")))
    now = re.sub(r"\*(Rysunek nowy|Rysunku tu|Zdjęcia tu)[^*]+\*", "", now)
    before = read(f"coursework/{old}.pl.md")
    before = re.sub("[1-4]\ufe0f\u20e3", "", before)  # the slides had four numbers as emoji
    assert Counter(re.findall(r"\d+", now)) == Counter(re.findall(r"\d+", before))


def test_references_of_the_paper():
    spec = importlib.util.spec_from_file_location("check_references", ROOT / "tools" / "check_references.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    found = module.check(read("coursework/2026_intelligent_cars.pl.md"))
    assert (found["entries"], found["never_cited"], found["cited_without_entry"]) == (44, [25], [])
    lengths = [len(found[k]) for k in ("with_doi", "with_link_only", "without_link", "without_year")]
    assert lengths == [12, 27, 5, 13]
    for name in ("reading-list.md", "reading-list.pl.md"):
        text = read(name)
        assert all(str(n) in text for n in (44, *lengths))


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(ROOT)))
def test_links_and_signs(page):
    text = page.read_text(encoding="utf-8")
    for target in re.findall(r"\]\((?!https?:|mailto:)([^)#]+)", text):
        assert (page.parent / target).exists(), target
    assert not set(text) & set("\u2014\u2013\u00b7\u2022")
