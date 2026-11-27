"""pytest tests for the Temperature class (INF201 Deliverable 4, Task 1).

Run with:  python -m pytest test_temperature.py -v
"""

import pytest

from temperature import Temperature

TOL = Temperature.TOLERANCE

# Reference points: (description, celsius, fahrenheit, kelvin)
REFERENCE_POINTS = [
    ("absolute zero", -273.15, -459.67, 0.0),
    ("Celsius-Fahrenheit crossover", -40.0, -40.0, 233.15),
    ("freezing point of water", 0.0, 32.0, 273.15),
    ("human body temperature", 37.0, 98.6, 310.15),
    ("boiling point of water", 100.0, 212.0, 373.15),
]
REFERENCE_IDS = [point[0] for point in REFERENCE_POINTS]


# 1. Initialization
class TestInitialization:
    def test_default_unit_is_celsius(self):
        t = Temperature(25)
        assert t.unit == "C"
        assert t.value == 25.0

    def test_value_is_stored_as_float(self):
        assert isinstance(Temperature(25, "C").value, float)

    @pytest.mark.parametrize("unit, expected", [("c", "C"), ("C", "C"), ("f", "F"), ("F", "F"),
                                                ("k", "K"), ("K", "K")])
    def test_unit_is_case_insensitive(self, unit, expected):
        assert Temperature(10, unit).unit == expected

    @pytest.mark.parametrize("attribute, new_value", [("value", 100.0), ("unit", "K")])
    def test_attributes_are_read_only(self, attribute, new_value):
        t = Temperature(25, "C")
        with pytest.raises(AttributeError):
            setattr(t, attribute, new_value)
        assert t.value == 25.0 and t.unit == "C"  # nothing changed

    def test_attributes_cannot_be_deleted(self):
        t = Temperature(25, "C")
        with pytest.raises(AttributeError):
            del t.value

    def test_no_new_attributes_can_be_added(self):
        t = Temperature(25, "C")
        with pytest.raises(AttributeError):
            t.colour = "red"


# 2. Validation
class TestValidation:
    @pytest.mark.parametrize("bad_unit", ["X", "", "Celsius", "kelvin", "CC", None, 5])
    def test_invalid_unit_raises_value_error(self, bad_unit):
        with pytest.raises(ValueError):
            Temperature(20, bad_unit)

    @pytest.mark.parametrize("value, unit", [(-273.16, "C"), (-459.68, "F"), (-0.01, "K"),
                                             (-1000, "c"), (-500, "f"), (-1, "k")])
    def test_below_absolute_zero_raises_value_error(self, value, unit):
        with pytest.raises(ValueError):
            Temperature(value, unit)

    @pytest.mark.parametrize("value, unit", [(-273.15, "C"), (-459.67, "F"), (0, "K")])
    def test_exactly_absolute_zero_is_allowed(self, value, unit):
        assert Temperature(value, unit).to_kelvin() == pytest.approx(0.0, abs=TOL)

    @pytest.mark.parametrize("bad_value", [float("nan"), float("inf")])
    def test_non_finite_value_raises_value_error(self, bad_value):
        with pytest.raises(ValueError):
            Temperature(bad_value, "C")

    @pytest.mark.parametrize("bad_value", ["25", None, True, [25]])
    def test_non_number_value_raises_type_error(self, bad_value):
        with pytest.raises(TypeError):
            Temperature(bad_value, "C")

    @pytest.mark.parametrize("bad_target", ["X", "", "Kelvin", None])
    def test_convert_to_invalid_unit_raises_value_error(self, bad_target):
        with pytest.raises(ValueError):
            Temperature(20, "C").convert_to(bad_target)


# 3. Conversions
class TestConversions:
    @pytest.mark.parametrize("name, c, f, k", REFERENCE_POINTS, ids=REFERENCE_IDS)
    def test_from_celsius(self, name, c, f, k):
        t = Temperature(c, "C")
        assert t.to_celsius() == pytest.approx(c, abs=TOL)
        assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)
        assert t.to_kelvin() == pytest.approx(k, abs=TOL)

    @pytest.mark.parametrize("name, c, f, k", REFERENCE_POINTS, ids=REFERENCE_IDS)
    def test_from_fahrenheit(self, name, c, f, k):
        t = Temperature(f, "F")
        assert t.to_celsius() == pytest.approx(c, abs=TOL)
        assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)
        assert t.to_kelvin() == pytest.approx(k, abs=TOL)

    @pytest.mark.parametrize("name, c, f, k", REFERENCE_POINTS, ids=REFERENCE_IDS)
    def test_from_kelvin(self, name, c, f, k):
        t = Temperature(k, "K")
        assert t.to_celsius() == pytest.approx(c, abs=TOL)
        assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)
        assert t.to_kelvin() == pytest.approx(k, abs=TOL)

    @pytest.mark.parametrize("name, c, f, k", REFERENCE_POINTS, ids=REFERENCE_IDS)
    def test_convert_to_returns_new_temperature(self, name, c, f, k):
        original = Temperature(c, "C")
        for target, expected in (("F", f), ("k", k), ("c", c)):
            converted = original.convert_to(target)
            assert isinstance(converted, Temperature)
            assert converted is not original
            assert converted.unit == target.upper()
            assert converted.value == pytest.approx(expected, abs=TOL)
        assert original.value == c and original.unit == "C"  # the original is unchanged

    def test_convert_absolute_zero_to_kelvin_is_not_negative(self):
        # Floating-point rounding must not produce -0.00 K or a tiny negative kelvin value
        t = Temperature(-459.67, "F").convert_to("K")
        assert t.value >= 0.0
        assert str(t) == "0.00 K"


# 4. Round-trip conversions
class TestRoundTrip:
    @pytest.mark.parametrize("celsius", [-273.15, -40.0, -17.5, 0.0, 25.0, 36.6, 37.0, 100.0, 1234.5678])
    def test_celsius_to_fahrenheit_to_kelvin_to_celsius(self, celsius):
        original = Temperature(celsius, "C")
        result = original.convert_to("F").convert_to("K").convert_to("C")
        assert result.unit == "C"
        assert result.value == pytest.approx(celsius, abs=TOL)
        assert result == original

    @pytest.mark.parametrize("value, unit", [(98.6, "F"), (0.0, "K"), (300.0, "K"), (-40.0, "F")])
    def test_round_trip_from_other_units(self, value, unit):
        original = Temperature(value, unit)
        result = original
        for target in ("C", "F", "K", unit):
            result = result.convert_to(target)
        assert result.unit == unit
        assert result == original


# 5. Cross-unit comparisons
class TestComparisons:
    @pytest.mark.parametrize("name, c, f, k", REFERENCE_POINTS, ids=REFERENCE_IDS)
    def test_equality_across_units(self, name, c, f, k):
        tc, tf, tk = Temperature(c, "C"), Temperature(f, "F"), Temperature(k, "K")
        assert tc == tf and tf == tk and tc == tk
        assert not (tc != tf) and not (tf != tk)

    def test_example_from_assignment(self):
        assert Temperature(0, "C") == Temperature(32, "F")

    def test_inequality_across_units(self):
        assert Temperature(0, "C") != Temperature(0, "F")
        assert Temperature(100, "C") != Temperature(100, "K")
        assert not (Temperature(0, "C") == Temperature(0, "F"))

    def test_ordering_across_units(self):
        freezing = Temperature(0, "C")
        body = Temperature(98.6, "F")
        boiling = Temperature(373.15, "K")
        assert freezing < body < boiling
        assert boiling > body > freezing
        assert freezing <= body <= boiling
        assert boiling >= body >= freezing
        assert not (boiling < freezing)
        assert not (freezing > boiling)
        assert not (boiling <= freezing)
        assert not (freezing >= boiling)

    def test_equal_temperatures_in_different_units(self):
        a, b = Temperature(37, "C"), Temperature(310.15, "K")
        assert a <= b and a >= b
        assert not (a < b) and not (a > b)

    def test_tolerance_is_used(self):
        assert Temperature(0, "C") == Temperature(5e-10, "C")    # difference smaller than 1e-9
        assert not (Temperature(0, "C") < Temperature(5e-10, "C"))
        assert Temperature(0, "C") != Temperature(1e-8, "C")      # difference larger than 1e-9
        assert Temperature(0, "C") < Temperature(1e-8, "C")

    def test_sorting_mixed_units(self):
        temps = [Temperature(212, "F"), Temperature(0, "K"), Temperature(37, "C"), Temperature(273.15, "K")]
        assert [repr(t) for t in sorted(temps)] == [
            "Temperature(0.0, 'K')", "Temperature(273.15, 'K')",
            "Temperature(37.0, 'C')", "Temperature(212.0, 'F')",
        ]

    @pytest.mark.parametrize("method", ["__eq__", "__ne__", "__lt__", "__le__", "__gt__", "__ge__"])
    @pytest.mark.parametrize("other", [0, 273.15, "0 C", None])
    def test_non_temperature_gives_not_implemented(self, method, other):
        assert getattr(Temperature(0, "C"), method)(other) is NotImplemented

    def test_operators_with_non_temperature(self):
        t = Temperature(0, "C")
        assert (t == 0) is False      # Python falls back to identity for == and !=
        assert (t != 0) is True
        with pytest.raises(TypeError):
            t < 5                     # ordering is not defined, so Python raises TypeError

    def test_temperature_is_unhashable(self):
        with pytest.raises(TypeError):
            hash(Temperature(0, "C"))


# 6. Formatting
class TestFormatting:
    @pytest.mark.parametrize("value, unit, expected", [
        (25, "C", "25.00 °C"),
        (98.6, "f", "98.60 °F"),
        (0, "K", "0.00 K"),
        (36.666, "C", "36.67 °C"),
        (-40, "F", "-40.00 °F"),
        (273.15, "k", "273.15 K"),
    ])
    def test_str(self, value, unit, expected):
        assert str(Temperature(value, unit)) == expected

    @pytest.mark.parametrize("value, unit, expected", [
        (25, "C", "Temperature(25.0, 'C')"),
        (98.6, "f", "Temperature(98.6, 'F')"),
        (0, "k", "Temperature(0.0, 'K')"),
        (-40.5, "F", "Temperature(-40.5, 'F')"),
    ])
    def test_repr(self, value, unit, expected):
        assert repr(Temperature(value, unit)) == expected

    def test_repr_can_recreate_the_object(self):
        t = Temperature(36.6, "C")
        copy = eval(repr(t))
        assert copy == t and copy.unit == t.unit and copy.value == t.value
