"""pytest tests for the Fraction class (INF201 Deliverable 4, Task 2).

Run with:  python -m pytest test_fraction.py -v
"""

import fractions
import itertools
import operator

import pytest

from fraction import Fraction


def parts(f):
    """Return (numerator, denominator) so results can be compared as plain tuples."""
    return f.numerator, f.denominator


def label(value):
    """Readable test names in the pytest output: Fraction(1, 2) -> '1/2' and (5, 6) -> '5/6'."""
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, tuple):
        return f"{value[0]}/{value[1]}"
    return None  # let pytest choose the name


# Initialiser
class TestInitialiser:
    def test_numerator_and_denominator_are_stored(self):
        assert parts(Fraction(3, 4)) == (3, 4)

    def test_default_denominator_is_one(self):
        assert parts(Fraction(5)) == (5, 1)

    @pytest.mark.parametrize("num, den, expected", [
        (2, 4, (1, 2)), (6, 8, (3, 4)), (10, 5, (2, 1)), (0, 7, (0, 1)), (-6, 8, (-3, 4)), (7, 7, (1, 1)),
    ], ids=label)
    def test_reduced_to_lowest_terms(self, num, den, expected):
        assert parts(Fraction(num, den)) == expected

    @pytest.mark.parametrize("num, den, expected", [(1, -2, (-1, 2)), (-1, -2, (1, 2)), (4, -6, (-2, 3)),
                                                    (0, -3, (0, 1))], ids=label)
    def test_denominator_is_always_positive(self, num, den, expected):
        f = Fraction(num, den)
        assert parts(f) == expected
        assert f.denominator > 0

    def test_zero_denominator_raises_zero_division_error(self):
        with pytest.raises(ZeroDivisionError):
            Fraction(1, 0)

    @pytest.mark.parametrize("num, den", [(1.5, 2), (1, 2.0), ("1", 2), (1, None), (True, 2), (1, False)])
    def test_non_integer_parts_raise_type_error(self, num, den):
        with pytest.raises(TypeError):
            Fraction(num, den)

    @pytest.mark.parametrize("attribute", ["numerator", "denominator"])
    def test_attributes_are_read_only(self, attribute):
        f = Fraction(1, 2)
        with pytest.raises(AttributeError):
            setattr(f, attribute, 0)
        assert parts(f) == (1, 2)


# Comparisons
class TestComparisons:
    def test_equal(self):
        assert Fraction(1, 2) == Fraction(1, 2)
        assert Fraction(1, 2) == Fraction(2, 4)
        assert Fraction(-1, 2) == Fraction(1, -2)
        assert Fraction(4, 2) == 2           # comparison with an int
        assert 2 == Fraction(4, 2)           # reflected comparison with an int
        assert not (Fraction(1, 2) == Fraction(1, 3))

    def test_not_equal(self):
        assert Fraction(1, 2) != Fraction(1, 3)
        assert Fraction(1, 2) != Fraction(-1, 2)
        assert Fraction(1, 2) != 1
        assert not (Fraction(1, 2) != Fraction(3, 6))

    def test_smaller_than(self):
        assert Fraction(1, 3) < Fraction(1, 2)
        assert Fraction(-1, 2) < Fraction(1, 3)
        assert Fraction(-3, 4) < Fraction(-1, 2)
        assert Fraction(1, 2) < 1 and -1 < Fraction(-1, 2)
        assert not (Fraction(1, 2) < Fraction(1, 2))
        assert not (Fraction(1, 2) < Fraction(1, 3))

    def test_smaller_than_or_equal(self):
        assert Fraction(1, 3) <= Fraction(1, 2)
        assert Fraction(1, 2) <= Fraction(2, 4)
        assert Fraction(2, 2) <= 1
        assert not (Fraction(1, 2) <= Fraction(1, 3))

    def test_greater_than(self):
        assert Fraction(1, 2) > Fraction(1, 3)
        assert Fraction(1, 3) > Fraction(-1, 2)
        assert Fraction(3, 2) > 1
        assert not (Fraction(1, 2) > Fraction(1, 2))
        assert not (Fraction(1, 3) > Fraction(1, 2))

    def test_greater_than_or_equal(self):
        assert Fraction(1, 2) >= Fraction(1, 3)
        assert Fraction(2, 4) >= Fraction(1, 2)
        assert Fraction(5, 5) >= 1
        assert not (Fraction(1, 3) >= Fraction(1, 2))

    def test_sorting(self):
        values = [Fraction(3, 4), Fraction(-1, 2), 0, Fraction(1, 3), Fraction(5, 4), 1]
        assert [str(v) for v in sorted(values)] == ["-1/2", "0", "1/3", "3/4", "1", "5/4"]

    @pytest.mark.parametrize("method", ["__eq__", "__ne__", "__lt__", "__le__", "__gt__", "__ge__"])
    @pytest.mark.parametrize("other", [0.5, "1/2", None])
    def test_unsupported_type_gives_not_implemented(self, method, other):
        assert getattr(Fraction(1, 2), method)(other) is NotImplemented

    def test_operators_with_unsupported_type(self):
        assert (Fraction(1, 2) == "1/2") is False
        assert (Fraction(1, 2) != "1/2") is True
        with pytest.raises(TypeError):
            Fraction(1, 2) < "1/2"


# Other special methods
class TestRepresentation:
    @pytest.mark.parametrize("f, expected", [(Fraction(3, 4), "Fraction(3, 4)"), (Fraction(2, -4), "Fraction(-1, 2)"),
                                             (Fraction(5), "Fraction(5, 1)")], ids=label)
    def test_repr(self, f, expected):
        assert repr(f) == expected

    @pytest.mark.parametrize("f, expected", [(Fraction(3, 4), "3/4"), (Fraction(-6, 4), "-3/2"), (Fraction(6, 3), "2"),
                                             (Fraction(0, 5), "0")], ids=label)
    def test_str(self, f, expected):
        assert str(f) == expected

    def test_repr_can_recreate_the_object(self):
        f = Fraction(-7, 12)
        assert eval(repr(f)) == f


class TestArithmetic:
    @pytest.mark.parametrize("a, b, expected", [
        (Fraction(1, 2), Fraction(1, 3), (5, 6)),
        (Fraction(1, 4), Fraction(1, 4), (1, 2)),
        (Fraction(1, 2), Fraction(-1, 2), (0, 1)),
        (Fraction(1, 2), 1, (3, 2)),
        (2, Fraction(1, 3), (7, 3)),
    ], ids=label)
    def test_add(self, a, b, expected):
        assert parts(a + b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (Fraction(1, 2), Fraction(1, 3), (1, 6)),
        (Fraction(1, 3), Fraction(1, 2), (-1, 6)),
        (Fraction(3, 2), 1, (1, 2)),
        (1, Fraction(1, 4), (3, 4)),
    ], ids=label)
    def test_subtract(self, a, b, expected):
        assert parts(a - b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (Fraction(2, 3), Fraction(3, 4), (1, 2)),
        (Fraction(-2, 3), Fraction(3, 5), (-2, 5)),
        (Fraction(1, 6), 3, (1, 2)),
        (4, Fraction(3, 8), (3, 2)),
        (Fraction(5, 7), 0, (0, 1)),
    ], ids=label)
    def test_multiply(self, a, b, expected):
        assert parts(a * b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (Fraction(1, 2), Fraction(1, 4), (2, 1)),
        (Fraction(2, 3), Fraction(-4, 9), (-3, 2)),
        (Fraction(3, 4), 3, (1, 4)),
        (1, Fraction(2, 5), (5, 2)),
    ], ids=label)
    def test_divide(self, a, b, expected):
        assert parts(a / b) == expected

    @pytest.mark.parametrize("a, b", [(Fraction(1, 2), Fraction(0, 3)), (Fraction(1, 2), 0), (1, Fraction(0))], ids=label)
    def test_divide_by_zero_raises_zero_division_error(self, a, b):
        with pytest.raises(ZeroDivisionError):
            a / b

    @pytest.mark.parametrize("f, exponent, expected", [
        (Fraction(2, 3), 2, (4, 9)), (Fraction(-1, 2), 3, (-1, 8)), (Fraction(5, 7), 0, (1, 1)),
        (Fraction(2, 3), -2, (9, 4)), (Fraction(-2, 3), -1, (-3, 2)),
    ], ids=label)
    def test_power(self, f, exponent, expected):
        assert parts(f ** exponent) == expected

    def test_zero_to_negative_power_raises_zero_division_error(self):
        with pytest.raises(ZeroDivisionError):
            Fraction(0) ** -1

    def test_unsupported_operand_raises_type_error(self):
        with pytest.raises(TypeError):
            Fraction(1, 2) + 0.5
        with pytest.raises(TypeError):
            Fraction(1, 2) * "2"
        with pytest.raises(TypeError):
            Fraction(1, 2) ** 0.5

    def test_operations_return_new_objects(self):
        a = Fraction(1, 2)
        b = a
        a += Fraction(1, 4)       # creates a new Fraction, because Fraction is immutable
        assert parts(a) == (3, 4)
        assert parts(b) == (1, 2)


class TestUnaryAndConversions:
    def test_negation(self):
        assert parts(-Fraction(3, 4)) == (-3, 4)
        assert parts(-Fraction(-3, 4)) == (3, 4)

    def test_absolute_value(self):
        assert parts(abs(Fraction(-3, 4))) == (3, 4)
        assert parts(abs(Fraction(3, 4))) == (3, 4)

    @pytest.mark.parametrize("f, expected", [(Fraction(1, 4), 0.25), (Fraction(-1, 3), -1 / 3), (Fraction(6, 3), 2.0)], ids=label)
    def test_float(self, f, expected):
        assert float(f) == pytest.approx(expected)

    def test_bool(self):
        assert bool(Fraction(1, 3)) is True
        assert bool(Fraction(0, 3)) is False

    def test_hash(self):
        assert hash(Fraction(1, 2)) == hash(Fraction(2, 4))
        assert hash(Fraction(4, 2)) == hash(2)
        assert len({Fraction(1, 2), Fraction(2, 4), Fraction(-3, -6), Fraction(1, 3)}) == 2
        prices = {Fraction(1, 2): "half"}
        assert prices[Fraction(5, 10)] == "half"


# Compare every operation with Python's built-in fractions.Fraction as a reference
SAMPLES = [(0, 1), (1, 2), (-3, 4), (5, 3), (7, -9), (-12, 8), (4, 1)]
PAIRS = list(itertools.product(SAMPLES, repeat=2))
OPERATIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv,
              "==": operator.eq, "!=": operator.ne, "<": operator.lt, "<=": operator.le,
              ">": operator.gt, ">=": operator.ge}


@pytest.mark.parametrize("symbol", OPERATIONS)
def test_matches_standard_library(symbol):
    op = OPERATIONS[symbol]
    for (a_num, a_den), (b_num, b_den) in PAIRS:
        ours = (Fraction(a_num, a_den), Fraction(b_num, b_den))
        reference = (fractions.Fraction(a_num, a_den), fractions.Fraction(b_num, b_den))
        if symbol == "/" and b_num == 0:
            continue  # division by zero is tested separately
        result, expected = op(*ours), op(*reference)
        if isinstance(expected, bool):
            assert result == expected, f"{ours[0]} {symbol} {ours[1]}"
        else:
            assert parts(result) == (expected.numerator, expected.denominator), f"{ours[0]} {symbol} {ours[1]}"
