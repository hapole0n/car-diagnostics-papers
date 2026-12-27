import pytest

from obd_read.frames import answer, decode, parse_hex, request, trouble_code
from obd_read.pids import BY_KEY, PIDS


def test_answer_with_and_without_the_frame_around_it():
    for line in ("41 0C 1A F8", "410C1AF8", "7E8 04 41 0C 1A F8", "7E8 04 41 0C 1A F8 55 55 55"):
        assert decode(parse_hex(line)).value == 1726.0


def test_question_for_the_engine_speed():
    assert request(0x0C).hex(" ") == "02 01 0c 55 55 55 55 55"


@pytest.mark.parametrize("pid", PIDS.values(), ids=lambda p: p.key)
def test_question_answer_and_value_fit_together(pid):
    frame = answer(pid, (pid.low + pid.high) / 3)
    assert len(frame) == 8
    reading = decode(frame)
    assert reading.pid is pid
    assert reading.value == pytest.approx((pid.low + pid.high) / 3, abs=pid.step / 2 + 1e-9)


def test_text_of_a_reading():
    assert str(decode(parse_hex("41 05 7B"))) == "Coolant temperature: 83 °C"
    assert str(decode(answer(BY_KEY["maf"], 8.25))) == "Mass air flow: 8.25 g/s"


def test_trouble_codes():
    """43 01 33 00 00 00 00 is the example of the ELM327 data sheet: one code, P0133."""
    assert decode(parse_hex("43 01 33 00 00 00 00")) == ["P0133"]
    assert decode(parse_hex("06 43 02 01 71 01 01")) == ["P0171", "P0101"]  # on CAN with the number of codes
    assert trouble_code(0xC1, 0x00) == "U0100"
    assert trouble_code(0x92, 0x34) == "B1234"
    assert trouble_code(0x5A, 0xBC) == "C1ABC"


def test_refusal_says_why():
    with pytest.raises(ValueError, match="service 01: PID not supported"):
        decode(parse_hex("03 7F 01 12"))


@pytest.mark.parametrize("line", ["", "hello", "41", "41 0C", "41 FE 00", "62 F1 90 00"])
def test_nonsense_is_refused(line):
    with pytest.raises(ValueError):
        decode(parse_hex(line))
