"""A Fraction class with exact rational arithmetic (INF201 Deliverable 4, Task 2)."""

from __future__ import annotations

import math


class Fraction:
    """An immutable fraction numerator/denominator, always stored in lowest terms.

    Both parts are integers and the stored denominator is always strictly positive: a negative
    denominator moves its sign to the numerator, so Fraction(1, -2) is stored as -1/2.
    Fractions can be compared with, and combined with, other fractions and integers.
    """

    __slots__ = ("_numerator", "_denominator")

    def __init__(self, numerator: int, denominator: int = 1) -> None:
        """Create a fraction. Raises TypeError for non-integers and ZeroDivisionError for denominator 0."""
        for name, part in (("numerator", numerator), ("denominator", denominator)):
            if isinstance(part, bool) or not isinstance(part, int):
                raise TypeError(f"{name} must be an integer, not {type(part).__name__}")
        if denominator == 0:
            raise ZeroDivisionError("denominator cannot be zero")

        if denominator < 0:  # keep the denominator strictly positive
            numerator, denominator = -numerator, -denominator
        divisor = math.gcd(numerator, denominator)  # reduce to lowest terms (gcd is always > 0 here)
        self._numerator = numerator // divisor
        self._denominator = denominator // divisor

    @property
    def numerator(self) -> int:
        """The numerator in lowest terms (read-only)."""
        return self._numerator

    @property
    def denominator(self) -> int:
        """The denominator in lowest terms, always > 0 (read-only)."""
        return self._denominator

    @staticmethod
    def _as_fraction(other: object) -> Fraction | None:
        """Return other as a Fraction if it is a Fraction or an int, otherwise None."""
        if isinstance(other, Fraction):
            return other
        if isinstance(other, int) and not isinstance(other, bool):
            return Fraction(other)
        return None

    # String representations
    def __repr__(self) -> str:
        """Unambiguous representation, e.g. Fraction(3, 4)."""
        return f"Fraction({self._numerator}, {self._denominator})"

    def __str__(self) -> str:
        """Human-readable representation, e.g. 3/4, or just 2 for a whole number."""
        if self._denominator == 1:
            return str(self._numerator)
        return f"{self._numerator}/{self._denominator}"

    # Comparisons. Denominators are positive, so a/b < c/d  <=>  a*d < c*b (exact, no floats).
    def __eq__(self, other: object) -> bool:
        """True if the fractions are equal. Works with other fractions and with integers."""
        other = self._as_fraction(other)
        if other is None:
            return NotImplemented
        # Both fractions are in lowest terms, so equal fractions have identical parts
        return self._numerator == other._numerator and self._denominator == other._denominator

    def __ne__(self, other: object) -> bool:
        """True if the fractions are not equal."""
        equal = self.__eq__(other)
        if equal is NotImplemented:
            return NotImplemented
        return not equal

    def _cross(self, other: object) -> tuple[int, int] | None:
        """Return (self.num * other.den, other.num * self.den), or None if other is not a number we support."""
        other = self._as_fraction(other)
        if other is None:
            return None
        return self._numerator * other._denominator, other._numerator * self._denominator

    def __lt__(self, other: Fraction | int) -> bool:
        """True if self is smaller than other."""
        cross = self._cross(other)
        if cross is None:
            return NotImplemented
        return cross[0] < cross[1]

    def __le__(self, other: Fraction | int) -> bool:
        """True if self is smaller than or equal to other."""
        cross = self._cross(other)
        if cross is None:
            return NotImplemented
        return cross[0] <= cross[1]

    def __gt__(self, other: Fraction | int) -> bool:
        """True if self is greater than other."""
        cross = self._cross(other)
        if cross is None:
            return NotImplemented
        return cross[0] > cross[1]

    def __ge__(self, other: Fraction | int) -> bool:
        """True if self is greater than or equal to other."""
        cross = self._cross(other)
        if cross is None:
            return NotImplemented
        return cross[0] >= cross[1]

    def __hash__(self) -> int:
        """Equal fractions have equal hashes, and Fraction(n, 1) hashes like the int n (since they are ==)."""
        if self._denominator == 1:
            return hash(self._numerator)
        return hash((self._numerator, self._denominator))

    # Arithmetic. The r-versions (__radd__ etc.) make e.g. 1 + Fraction(1, 2) work.
    def __add__(self, other: Fraction | int) -> Fraction:
        """Return self + other as a new Fraction."""
        other = self._as_fraction(other)
        if other is None:
            return NotImplemented
        return Fraction(self._numerator * other._denominator + other._numerator * self._denominator,
                        self._denominator * other._denominator)

    __radd__ = __add__  # addition is commutative

    def __sub__(self, other: Fraction | int) -> Fraction:
        """Return self - other as a new Fraction."""
        other = self._as_fraction(other)
        if other is None:
            return NotImplemented
        return self + (-other)

    def __rsub__(self, other: int) -> Fraction:
        """Return other - self, used for e.g. 1 - Fraction(1, 4)."""
        other = self._as_fraction(other)
        if other is None:
            return NotImplemented
        return other - self

    def __mul__(self, other: Fraction | int) -> Fraction:
        """Return self * other as a new Fraction."""
        other = self._as_fraction(other)
        if other is None:
            return NotImplemented
        return Fraction(self._numerator * other._numerator, self._denominator * other._denominator)

    __rmul__ = __mul__  # multiplication is commutative

    def __truediv__(self, other: Fraction | int) -> Fraction:
        """Divide by another fraction or integer. Raises ZeroDivisionError when dividing by zero."""
        other = self._as_fraction(other)
        if other is None:
            return NotImplemented
        if other._numerator == 0:
            raise ZeroDivisionError("cannot divide by a zero fraction")
        return Fraction(self._numerator * other._denominator, self._denominator * other._numerator)

    def __rtruediv__(self, other: int) -> Fraction:
        """Return other / self, used for e.g. 1 / Fraction(2, 5)."""
        other = self._as_fraction(other)
        if other is None:
            return NotImplemented
        return other / self

    def __pow__(self, exponent: int) -> Fraction:
        """Raise to an integer power. A negative exponent inverts the fraction: (2/3)**-2 = 9/4."""
        if isinstance(exponent, bool) or not isinstance(exponent, int):
            return NotImplemented
        if exponent >= 0:
            return Fraction(self._numerator ** exponent, self._denominator ** exponent)
        if self._numerator == 0:
            raise ZeroDivisionError("0 cannot be raised to a negative power")
        return Fraction(self._denominator ** -exponent, self._numerator ** -exponent)

    # Unary operators and conversions
    def __neg__(self) -> Fraction:
        """Return -self."""
        return Fraction(-self._numerator, self._denominator)

    def __abs__(self) -> Fraction:
        """Return the absolute value of self."""
        return Fraction(abs(self._numerator), self._denominator)

    def __float__(self) -> float:
        """Return the fraction as a float (may be rounded)."""
        return self._numerator / self._denominator

    def __bool__(self) -> bool:
        """A fraction is False only when it equals zero."""
        return self._numerator != 0
