import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

from obd_read import report
from obd_read.cli import main

RESULTS = Path(__file__).parents[1] / "results.json"


def test_decode(capsys):
    assert main(["decode", "41 0C 1A F8", "43 01 33 00 00 00 00"]) == 0
    out = capsys.readouterr().out
    assert "Engine speed: 1726.0 rpm" in out
    assert "P0133" in out


def test_refusal_ends_with_an_error(capsys):
    assert main(["decode", "7F 01 12"]) == 2
    assert "PID not supported" in capsys.readouterr().err


def test_table(capsys):
    assert main(["pids"]) == 0
    assert "7DF 02 01 0C" in capsys.readouterr().out


def test_closed_pipe_is_no_error():
    """`obd-read pids | head -1`: the reader goes away before the table is finished."""
    code = "import sys; from obd_read.cli import main; sys.stdin.readline(); sys.exit(main(['pids']))"
    run = subprocess.Popen([sys.executable, "-c", code], stdin=-1, stdout=-1, stderr=-1, text=True)
    run.stdout.close()
    run.stdin.write("go\n")
    run.stdin.close()
    assert run.wait(timeout=60) == 0
    assert "Traceback" not in run.stderr.read()


def test_drive_as_csv(tmp_path):
    file = tmp_path / "drive.csv"
    assert main(["drive", "--fault", "leak", "--every", "100", "--csv", str(file)]) == 0
    rows = file.read_text(encoding="utf-8").splitlines()
    assert rows[0].startswith("second,load,ect,stft,ltft")
    assert len(rows) == 13


def test_one_screen(capsys):
    assert main(["live", "--at", "1100"]) == 0
    out = capsys.readouterr().out
    line = next(x for x in out.splitlines() if x.startswith("Both fuel trims"))
    assert line.endswith("<<")
    assert "SIMULATED DRIVE  18:20" in out


@pytest.fixture
def stored():
    return json.loads(RESULTS.read_text(encoding="utf-8"))


def test_comparison_notices_a_changed_result(stored):
    assert report.differences(stored, copy.deepcopy(stored)) == []
    new = copy.deepcopy(stored)
    new["growing"]["faults"]["maf"]["values"]["maf"]["median_s"] = 400
    new["pattern"]["leak"]["idle"] = 0.0
    assert len(report.differences(stored, new)) == 2


def test_part_of_the_results(stored, tmp_path, capsys):
    file = tmp_path / "r.json"
    file.write_text(RESULTS.read_text(encoding="utf-8"), encoding="utf-8")
    assert main(["reproduce", "--only", "averaging", "--write", "--file", str(file)]) == 0
    assert json.loads(file.read_text(encoding="utf-8"))["growing"] == stored["growing"]
    assert main(["reproduce", "--only", "averaging", "--file", str(file)]) == 0
    assert "agrees" in capsys.readouterr().out
