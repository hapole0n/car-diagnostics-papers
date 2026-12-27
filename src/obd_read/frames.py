"""Questions and answers on the CAN bus (ISO 15765-4) as far as one frame carries them, and trouble codes."""

from __future__ import annotations

from dataclasses import dataclass

from obd_read.pids import PIDS, Pid, supported

REQUEST_ID = 0x7DF
SYSTEMS = "PCBU"  # powertrain, chassis, body, network
REFUSALS = {0x10: "general reject", 0x11: "service not supported", 0x12: "PID not supported", 0x22: "not now"}


@dataclass(frozen=True)
class Reading:
    pid: Pid
    value: float

    def __str__(self) -> str:
        digits = 0 if self.pid.step >= 1 else 2 if self.pid.step < 0.1 else 1
        return f"{self.pid.name}: {self.value:.{digits}f} {self.pid.unit}".rstrip()


def parse_hex(text: str) -> bytes:
    """Bytes of a line as testers print it. An identifier such as 7E8 in front is allowed and dropped."""
    words = text.replace(":", " ").split()
    if words and len(words[0]) == 3:
        words = words[1:]
    try:
        return bytes.fromhex("".join(words))
    except ValueError as error:
        raise ValueError(f"not a line of hex bytes: {text!r}") from error


def request(number: int, service: int = 0x01) -> bytes:
    """Data of the frame that asks for one value: length, service, PID, padding."""
    return bytes([2, service, number]) + bytes([0x55] * 5)


def answer(pid: Pid, value: float) -> bytes:
    """Data of the frame that a control unit sends back."""
    body = bytes([0x41, pid.number]) + pid.encode(value)
    return bytes([len(body)]) + body + bytes([0x55] * (7 - len(body)))


def decode(data: bytes) -> Reading | list[int] | list[str]:
    """One answer. With or without the length byte of the CAN frame in front."""
    if data and data[0] < 8 and len(data) > data[0] >= 2:
        data = data[1 : 1 + data[0]]
    if len(data) == 3 and data[0] == 0x7F:
        raise ValueError(f"the control unit refused service {data[1]:02X}: {REFUSALS.get(data[2], f'{data[2]:02X}')}")
    if data and data[0] == 0x43:
        return trouble_codes(data[1:])
    if len(data) < 3 or data[0] != 0x41:
        raise ValueError("expected an answer to service 01 (first byte 41) or 03 (first byte 43)")
    number, rest = data[1], data[2:]
    if number % 0x20 == 0:
        return supported(rest[:4], number)
    if number not in PIDS:
        raise ValueError(f"PID {number:02X} is not in the table of this tool")
    return Reading(PIDS[number], PIDS[number].decode(rest))


def trouble_code(high: int, low: int) -> str:
    """Two bytes of service 03: two bits for the system, two for the first digit, the rest as it is."""
    return f"{SYSTEMS[high >> 6]}{high >> 4 & 3}{high & 15:X}{low:02X}"


def trouble_codes(data: bytes) -> list[str]:
    """Pairs of bytes. On a CAN bus one byte with the number of codes stands in front, so the length is odd."""
    if len(data) % 2:
        data = data[1:]
    return [trouble_code(a, b) for a, b in zip(data[::2], data[1::2], strict=True) if a or b]
