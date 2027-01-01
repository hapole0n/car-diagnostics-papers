"""Command line. The tool talks to no car: it decodes lines that you paste, and every drive in it is simulated."""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path

from obd_read import __version__, detect, report
from obd_read.engine import FAULTS, FULL, SIGNALS, Fault, drive
from obd_read.frames import Reading, decode, parse_hex, request
from obd_read.pids import BY_KEY, PIDS

RED, PLAIN, HOME = "\x1b[41;97m", "\x1b[0m", "\x1b[H\x1b[2J"


def show_decoded(args) -> int:
    for line in args.line:
        found = decode(parse_hex(line))
        if isinstance(found, Reading):
            print(f"{found}   [{found.pid.formula}]")
        elif found and isinstance(found[0], str):
            print("trouble codes: " + ", ".join(found))
        else:
            names = [f"{n:02X} {PIDS[n].name if n in PIDS else ''}".strip() for n in found]
            print("supported: " + ", ".join(names) if names else "nothing")
    return 0


def show_table(_args) -> int:
    print(f"{'PID':4} {'value':38} {'unit':5} {'from':>8} {'to':>9}  {'formula':22} question on the bus")
    for p in PIDS.values():
        ask = request(p.number)[:3].hex(" ").upper()
        print(f"{p.number:02X}   {p.name:38} {p.unit:5} {p.low:8.0f} {p.high:9.5g}  {p.formula:22} 7DF {ask}")
    return 0


def simulate(kind: str, seed: int, healthy: int = 0):
    """One car with the fault, and healthy cars to compare it with if they are wanted."""
    faults = [Fault()] * healthy + [Fault(kind, FULL[kind])]
    return detect.with_calculated(drive(faults, seed))


def save_drive(args) -> int:
    log = simulate(args.fault, args.seed)
    out = open(args.csv, "w", newline="", encoding="utf-8") if args.csv else sys.stdout  # noqa: SIM115
    try:
        table = csv.writer(out)
        table.writerow(["second", *SIGNALS])
        for t in range(0, len(log["rpm"]), args.every):
            table.writerow([t, *(f"{log[k][t, 0]:.4g}" for k in SIGNALS)])
    finally:
        if args.csv:
            out.close()
    print(f"simulated drive, {FAULTS[args.fault]}", file=sys.stderr)
    return 0


def screen(log, reference, distance, second: int, kind: str, color: bool) -> str:
    rows = [f"SIMULATED DRIVE  {second // 60:02d}:{second % 60:02d}   {FAULTS[kind]}", ""]
    for key in detect.VALUES:
        pid = BY_KEY.get(key)
        away = distance[key][second, 0]
        value, unit = log[key][second, -1], pid.unit if pid else "%" if key == "trim" else ""
        alarm = second >= detect.START and away > reference.limit[key]
        bar = "#" * min(20, int(10 * away / reference.limit[key]))
        text = f"{detect.name(key):36} {value:9.2f} {unit:5} {bar:20}"
        rows.append(f"{RED}{text}{PLAIN}" if alarm and color else text + ("  <<" if alarm else ""))
    return "\n".join([*rows, "", "bar: distance from healthy cars, 10 signs are the limit"])


def show_live(args) -> int:
    print("simulating 60 healthy cars and this one ...", file=sys.stderr)
    log = simulate(args.fault, args.seed, 60)
    reference = detect.Reference(detect.pick(log, slice(0, 30)), detect.pick(log, slice(30, 60)))
    one = detect.pick(log, slice(60, 61))
    distance = {k: reference.distance(k, one) for k in detect.VALUES}
    if args.at is not None:
        print(screen(one, reference, distance, args.at, args.fault, sys.stdout.isatty()))
        return 0
    try:
        for second in range(0, len(log["rpm"]), max(1, round(args.speed / 10))):
            print(HOME + screen(one, reference, distance, second, args.fault, True), flush=True)
            time.sleep(max(1, round(args.speed / 10)) / args.speed)
    except KeyboardInterrupt:
        print()
    return 0


def show_first(args) -> int:
    result = detect.race(args.cars, args.healthy, 0.0 if args.same_car else 1.0, args.seed)
    for kind in detect.KINDS if args.fault == "none" else [args.fault]:
        found = result["faults"][kind]
        print(f"\n{FAULTS[kind]} ({args.cars} simulated cars, the fault grows from 300 s to 1200 s)")
        if not found["order"]:
            print("  no value shows it in half of the cars")
        for place, key in enumerate(found["order"], 1):
            row = found["values"][key]
            share = f"at {row['fault_then'] / FULL[kind]:.0%} of the full fault"
            own = "   the sensor that fails" if detect.OWN.get(kind) == key else ""
            print(f"  {place}. {detect.name(key):36} {row['median_s']:5d} s  {share}{own}")
    return 0


def reproduce(args) -> int:
    path = Path(args.file)
    result = report.measure(args.only)
    if args.write:
        before = json.loads(path.read_text(encoding="utf-8")) if args.only and path.exists() else {}
        report.write(path, before | result)
        print(f"written: {path}")
        return 0
    wrong = report.differences(json.loads(path.read_text(encoding="utf-8")), result)
    print("\n".join(wrong) or f"{path} agrees with a new calculation")
    return 1 if wrong else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="obd-read", description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)

    p = commands.add_parser("decode", help='answers of a car in hex, for example "41 0C 1A F8"')
    p.add_argument("line", nargs="+")
    p.set_defaults(run=show_decoded)

    p = commands.add_parser("pids", help="table of the values this tool knows")
    p.set_defaults(run=show_table)

    p = commands.add_parser("drive", help="one simulated drive as CSV")
    p.add_argument("--csv", help="file, without it the table goes to the screen")
    p.add_argument("--every", type=int, default=1, metavar="S", help="one row every S seconds")
    p.set_defaults(run=save_drive)
    q = commands.add_parser("live", help="screen of a tester during a simulated drive")
    q.add_argument("--speed", type=float, default=30, help="how many seconds of the drive pass in one second")
    q.add_argument("--at", type=int, metavar="S", help="show only the screen at second S")
    q.set_defaults(run=show_live)
    r = commands.add_parser("first", help="which value shows the fault first, over many simulated cars")
    r.add_argument("--cars", type=int, default=20)
    r.add_argument("--healthy", type=int, default=40)
    r.add_argument("--same-car", action="store_true", help="compare the car with itself, not with others of its model")
    r.set_defaults(run=show_first)
    for x, default in ((p, "none"), (q, "maf"), (r, "none")):
        x.add_argument("--fault", choices=list(FAULTS), default=default)
        x.add_argument("--seed", type=int, default=1)

    p = commands.add_parser("reproduce", help="calculate all numbers of the README again and compare them")
    p.add_argument("--file", default="results.json")
    p.add_argument("--write", action="store_true", help="write the file instead of comparing")
    p.add_argument("--only", choices=list(report.PARTS), help="only one part")
    p.set_defaults(run=reproduce)

    args = parser.parse_args(argv)
    try:
        code = args.run(args)
        sys.stdout.flush()
        return code
    except ValueError as error:
        print(f"obd-read: {error}", file=sys.stderr)
        return 2
    except BrokenPipeError:  # for example `obd-read pids | head -3`
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 0
