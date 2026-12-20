import pytest

from apps.demo.roman import MAX_VALUE, RomanNumeral, from_roman, to_roman

CASES = [
    (1, "I"),
    (4, "IV"),
    (6, "VI"),
    (9, "IX"),
    (18, "XVIII"),
    (19, "XIX"),
    (38, "XXXVIII"),
    (39, "XXXIX"),
    (40, "XL"),
    (90, "XC"),
    (98, "XCVIII"),
    (388, "CCCLXXXVIII"),
    (400, "CD"),
    (499, "CDXCIX"),
    (867, "DCCCLXVII"),
    (900, "CM"),
    (1998, "MCMXCVIII"),
    (3999, "MMMCMXCIX"),
]


@pytest.mark.parametrize(("number", "numeral"), CASES)
def test_known_values(number: int, numeral: str) -> None:
    assert to_roman(number) == numeral
    assert from_roman(numeral) == number


def test_round_trip_every_number() -> None:
    for n in range(1, MAX_VALUE + 1):
        assert from_roman(to_roman(n)) == n


def test_from_roman_ignores_case_and_whitespace() -> None:
    assert from_roman("  mcmxcviii ") == 1998


@pytest.mark.parametrize("number", [0, -1, 4000, 10**6])
def test_to_roman_out_of_range(number: int) -> None:
    with pytest.raises(ValueError):
        to_roman(number)


@pytest.mark.parametrize("value", [1.0, None, True, "5"])
def test_to_roman_wrong_type(value: object) -> None:
    with pytest.raises(TypeError):
        to_roman(value)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "numeral", ["", "   ", "IIII", "IM", "VX", "MMMM", "IIV", "XXL", "VV", "Z", "4", "I V", "CMC"]
)
def test_from_roman_invalid(numeral: str) -> None:
    with pytest.raises(ValueError):
        from_roman(numeral)


def test_from_roman_wrong_type() -> None:
    with pytest.raises(TypeError):
        from_roman(5)  # type: ignore[arg-type]


def test_roman_numeral_class() -> None:
    five = RomanNumeral(5)
    assert five.int == 5
    assert five.rom == "V"
    assert str(five) == "V"
    assert repr(five) == "RomanNumeral(5)"
    assert RomanNumeral("XII").int == 12
    assert five + 3 == 8
    assert 3 + five == 8
    assert five + RomanNumeral(3) == 8
    assert five == RomanNumeral("V")
    assert five != 5
    assert len({five, RomanNumeral(5)}) == 1
    with pytest.raises(TypeError):
        five + "x"
    with pytest.raises(TypeError):
        five + True
    with pytest.raises(ValueError):
        RomanNumeral(0)
    with pytest.raises(ValueError):
        RomanNumeral("IIII")


def test_dotless_i_rejected() -> None:
    for text in ["\u0131", "x\u0131\u0131"]:
        with pytest.raises(ValueError):
            from_roman(text)


def test_huge_input_messages_are_short() -> None:
    with pytest.raises(ValueError) as err:
        from_roman("M" * 100_000)
    assert len(str(err.value)) < 80
    with pytest.raises(ValueError, match="outside 1 to 3999"):
        to_roman(10**5000)
