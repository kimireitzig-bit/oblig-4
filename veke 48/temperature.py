"""A Temperature class that supports Celsius, Fahrenheit and Kelvin (INF201 Deliverable 4, Task 1)."""

from __future__ import annotations

import math
from numbers import Real


class Temperature:
    """An immutable temperature in Celsius ("C"), Fahrenheit ("F") or Kelvin ("K").

    The unit is case-insensitive and stored in upper case. Temperatures below absolute zero
    (0 K) are rejected. Comparisons work across units and use a tolerance of 1e-9.
    """

    UNITS = ("C", "F", "K")
    TOLERANCE = 1e-9
    _SYMBOLS = {"C": "°C", "F": "°F", "K": "K"}  # SI writes kelvin without a degree sign

    __slots__ = ("_value", "_unit")

    def __init__(self, value: float, unit: str = "C") -> None:
        """Create a temperature. Raises ValueError for an unknown unit or a value below 0 K."""
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(f"value must be a real number, not {type(value).__name__}")
        if not math.isfinite(value):
            raise ValueError(f"value must be a finite number, not {value}")

        self._value = float(value)
        self._unit = self._check_unit(unit)

        if self.to_kelvin() < -self.TOLERANCE:
            raise ValueError(f"{self._value} {self._unit} is below absolute zero (0 K)")

    @classmethod
    def _check_unit(cls, unit: str) -> str:
        """Return the unit in upper case, or raise ValueError if it is not "C", "F" or "K"."""
        if not isinstance(unit, str) or unit.upper() not in cls.UNITS:
            raise ValueError(f"unit must be one of 'C', 'F' or 'K', not {unit!r}")
        return unit.upper()

    # Read-only attributes: properties without a setter
    @property
    def value(self) -> float:
        """The numeric value of the temperature (read-only)."""
        return self._value

    @property
    def unit(self) -> str:
        """The unit of the temperature: "C", "F" or "K" (read-only)."""
        return self._unit

    # Conversions
    def to_celsius(self) -> float:
        """Return the temperature in degrees Celsius."""
        if self._unit == "K":
            return self._value - 273.15
        if self._unit == "F":
            return (self._value - 32) * 5 / 9
        return self._value

    def to_fahrenheit(self) -> float:
        """Return the temperature in degrees Fahrenheit."""
        if self._unit == "C":
            return self._value * 9 / 5 + 32
        if self._unit == "K":
            return (self._value - 273.15) * 9 / 5 + 32
        return self._value

    def to_kelvin(self) -> float:
        """Return the temperature in kelvin."""
        if self._unit == "C":
            return self._value + 273.15
        if self._unit == "F":
            return (self._value - 32) * 5 / 9 + 273.15
        return self._value

    def convert_to(self, target_unit: str) -> Temperature:
        """Return a new Temperature in target_unit (case-insensitive). Raises ValueError if it is invalid."""
        target = self._check_unit(target_unit)
        converters = {"C": self.to_celsius, "F": self.to_fahrenheit, "K": self.to_kelvin}
        new_value = converters[target]()
        if target == "K":
            # Rounding errors can give e.g. -5.7e-14 K for -459.67 °F, which is absolute zero.
            new_value = max(new_value, 0.0)
        return Temperature(new_value, target)

    # String representations
    def __repr__(self) -> str:
        """Unambiguous representation, e.g. Temperature(25.0, 'C')."""
        return f"Temperature({self._value!r}, {self._unit!r})"

    def __str__(self) -> str:
        """Human-readable representation with two decimals, e.g. 25.00 °C."""
        return f"{self._value:.2f} {self._SYMBOLS[self._unit]}"

    # Comparisons: both temperatures are converted to kelvin and compared with a tolerance
    def _difference(self, other: object) -> float | None:
        """Return self - other in kelvin, or None if other is not a Temperature."""
        if not isinstance(other, Temperature):
            return None
        return self.to_kelvin() - other.to_kelvin()

    def __eq__(self, other: object) -> bool:
        """True if the temperatures are equal within the tolerance (any units)."""
        diff = self._difference(other)
        if diff is None:
            return NotImplemented
        return abs(diff) <= self.TOLERANCE

    def __ne__(self, other: object) -> bool:
        """True if the temperatures differ by more than the tolerance."""
        diff = self._difference(other)
        if diff is None:
            return NotImplemented
        return abs(diff) > self.TOLERANCE

    def __lt__(self, other: Temperature) -> bool:
        """True if self is colder than other by more than the tolerance."""
        diff = self._difference(other)
        if diff is None:
            return NotImplemented
        return diff < -self.TOLERANCE

    def __le__(self, other: Temperature) -> bool:
        """True if self is colder than, or equal to, other."""
        diff = self._difference(other)
        if diff is None:
            return NotImplemented
        return diff <= self.TOLERANCE

    def __gt__(self, other: Temperature) -> bool:
        """True if self is warmer than other by more than the tolerance."""
        diff = self._difference(other)
        if diff is None:
            return NotImplemented
        return diff > self.TOLERANCE

    def __ge__(self, other: Temperature) -> bool:
        """True if self is warmer than, or equal to, other."""
        diff = self._difference(other)
        if diff is None:
            return NotImplemented
        return diff >= -self.TOLERANCE

    # Equality uses a tolerance, so no hash function can agree with it (equal objects must have equal
    # hashes). Temperatures are therefore unhashable and cannot be used in sets or as dict keys.
    __hash__ = None
