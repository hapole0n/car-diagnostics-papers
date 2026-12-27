"""Compares the references in brackets in the paper of 2026 with its bibliography. No link is opened here.

python tools/check_references.py            prints what does not fit
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

TEXT = Path(__file__).resolve().parents[1] / "coursework" / "2026_intelligent_cars.pl.md"
DOI = re.compile(r"https://doi\.org/10\.\d{4,9}/[^\s]+$")


def check(text: str) -> dict:
    body, listing = text.split("## Bibliografia")
    entries = {int(n): line for n, line in re.findall(r"^\[(\d+)\] (.+)$", listing, re.M)}
    cited: dict[int, int] = {}
    for group in re.findall(r"\[([\d; ]+)\]", body):
        for number in map(int, group.split(";")):
            cited[number] = cited.get(number, 0) + 1
    return {
        "entries": len(entries),
        "never_cited": sorted(set(entries) - set(cited)),
        "cited_without_entry": sorted(set(cited) - set(entries)),
        "with_doi": sorted(n for n, line in entries.items() if DOI.search(line)),
        "with_link_only": sorted(n for n, line in entries.items() if "http" in line and not DOI.search(line)),
        "without_link": sorted(n for n, line in entries.items() if "http" not in line),
        "without_year": sorted(n for n, line in entries.items() if "(n.d." in line),
        "entries_text": entries,
    }


def main() -> int:
    found = check(TEXT.read_text(encoding="utf-8"))
    entries = found.pop("entries_text")
    for key, value in found.items():
        print(f"{key}: {len(value) if isinstance(value, list) else value} {value if isinstance(value, list) else ''}".rstrip())
    for number in found["never_cited"]:
        print(f"  [{number}] {entries[number][:90]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
