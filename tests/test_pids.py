"""The table of service 01 against examples that are published in many places, and against its own bytes."""

import numpy as np
import pytest

from obd_read.pids import BY_KEY, PIDS, supported

# the answer of a control unit and the value that tutorials and data sheets give for it
PUBLISHED = [
    ("0C", "1A F8", 1726.0),  # the usual example for the engine speed
    ("05", "7B", 83.0),
    ("0D", "32", 50.0),
]


@pytest.mark.parametrize(("number", "data", "value"), PUBLISHED)
def test_published_examples(number, data, value):
    assert PIDS[int(number, 16)].decode(bytes.fromhex(data)) == value


# lowest and highest value of the table in the standard
RANGES = {
    "load": (0, 100), "ect": (-40, 215), "stft": (-100, 99.21875), "ltft": (-100, 99.21875), "map": (0, 255),
    "rpm": (0, 16383.75), "speed": (0, 255), "timing": (-64, 63.5), "iat": (-40, 215), "maf": (0, 655.35),
    "throttle": (0, 100), "o2": (0, 1.275), "runtime": (0, 65535), "fuel": (0, 100), "baro": (0, 255),
    "voltage": (0, 65.535), "lambda": (0, 1.99997), "ambient": (-40, 215), "oil": (-40, 215), "rate": (0, 3276.75),
}  # fmt: skip


@pytest.mark.parametrize("key", RANGES)
def test_ranges_of_the_standard(key):
    pid = BY_KEY[key]
    assert (pid.low, pid.high) == pytest.approx(RANGES[key], abs=1e-4)


def test_every_value_has_a_range_to_check():
    assert set(RANGES) == set(BY_KEY)


@pytest.mark.parametrize("pid", PIDS.values(), ids=lambda p: p.key)
def test_bytes_and_back(pid):
    numbers = {0, 1, 127, 128, 255, pid.top // 3, pid.top}
    for raw in numbers:
        if raw <= pid.top:
            data = raw.to_bytes(pid.size, "big")
            assert pid.encode(pid.decode(data)) == data


@pytest.mark.parametrize("pid", PIDS.values(), ids=lambda p: p.key)
def test_formula_in_the_table_is_the_formula_in_use(pid):
    a, b = 0x5A, 0xC3
    text = pid.formula.replace("256 A", "256 * A").replace("^", "**")
    expected = eval(text, {"A": a, "B": b})  # the text comes from the table of this package
    assert pid.decode(bytes([a, b])[: pid.size]) == pytest.approx(expected)


def test_a_tester_rounds_to_the_step_and_stops_at_the_ends():
    trim = BY_KEY["stft"]
    assert trim.seen(0.3) == 0.0
    assert trim.seen(0.5) == pytest.approx(0.78125)
    assert trim.seen(400) == pytest.approx(99.21875)
    assert np.allclose(BY_KEY["ect"].seen(np.array([-80.0, 89.6])), [-40, 90])


def test_supported_values_published_example():
    """BE 1F A8 13 is the example of the encyclopaedias for the answer to PID 00."""
    found = supported(bytes.fromhex("BE1FA813"))
    assert " ".join(f"{n:02X}" for n in found) == "01 03 04 05 06 07 0C 0D 0E 0F 10 11 13 15 1C 1F 20"
    assert supported(bytes.fromhex("80000001"), 0x20) == [0x21, 0x40]


def test_too_few_bytes():
    with pytest.raises(ValueError, match="needs 2 bytes"):
        BY_KEY["rpm"].decode(b"\x1a")
