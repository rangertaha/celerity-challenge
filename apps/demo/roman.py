"""Converting between integers and Roman numerals."""

from __future__ import annotations

import builtins
from typing import Any

MIN_VALUE = 1
MAX_VALUE = 3999

ROMAN_TABLE = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)


def to_roman(number: int) -> str:
    """Return ``number`` (1 to 3999) as a Roman numeral."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError(f"expected an int, got {type(number).__name__}")
    if not MIN_VALUE <= number <= MAX_VALUE:
        raise ValueError(f"number is outside {MIN_VALUE} to {MAX_VALUE}")
    parts = []
    for value, chars in ROMAN_TABLE:
        count, number = divmod(number, value)
        parts.append(chars * count)
    return "".join(parts)


def from_roman(numeral: str) -> int:
    """Return the value of a Roman numeral such as ``"MCMXCVIII"``.

    Case and surrounding whitespace are ignored. Numerals that aren't in
    standard form, like ``"IIII"`` or ``"IM"``, raise ``ValueError``.
    """
    if not isinstance(numeral, str):
        raise TypeError(f"expected a str, got {type(numeral).__name__}")
    text = numeral.strip()
    # upper() would turn the dotless i (U+0131) into "I".
    text = text.upper() if text.isascii() else ""
    total = 0
    pos = 0
    for value, chars in ROMAN_TABLE:
        while text.startswith(chars, pos):
            total += value
            pos += len(chars)
    # Reading greedily accepts things like "IIII"; only the standard form round-trips.
    if not text or pos != len(text) or total > MAX_VALUE or to_roman(total) != text:
        shown = numeral if len(numeral) <= 20 else numeral[:20] + "..."
        raise ValueError(f"{shown!r} is not a valid Roman numeral")
    return total


class RomanNumeral:
    """A number that can be read as an int or as a Roman numeral."""

    def __init__(self, value: builtins.int | str) -> None:
        if isinstance(value, str):
            self.x = from_roman(value)
        else:
            to_roman(value)
            self.x = value

    @property
    def int(self) -> builtins.int:
        return self.x

    @property
    def rom(self) -> str:
        return to_roman(self.x)

    def __add__(self, other: Any) -> builtins.int:
        if isinstance(other, RomanNumeral):
            return self.x + other.x
        if isinstance(other, int) and not isinstance(other, bool):
            return self.x + other
        return NotImplemented

    __radd__ = __add__

    def __eq__(self, other: object) -> bool:
        if isinstance(other, RomanNumeral):
            return self.x == other.x
        return NotImplemented

    def __hash__(self) -> builtins.int:
        return hash(self.x)

    def __str__(self) -> str:
        return self.rom

    def __repr__(self) -> str:
        return f"RomanNumeral({self.x})"
