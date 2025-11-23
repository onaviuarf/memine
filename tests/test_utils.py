"""Tests for the utils module."""

import unittest
from legume.utils import (
    convert_units,
    calculate_cooking_time,
    calculate_servings,
    soak_time_calculator,
    estimate_expansion
)


class TestConvertUnits(unittest.TestCase):
    """Test unit conversion functions."""

    def test_cups_to_grams(self):
        """Test converting cups to grams."""
        result = convert_units(1, "cups", "grams", "beans")
        self.assertAlmostEqual(result, 184, delta=1)

    def test_grams_to_cups(self):
        """Test converting grams to cups."""
        result = convert_units(184, "grams", "cups", "beans")
        self.assertAlmostEqual(result, 1, delta=0.1)

    def test_grams_to_ounces(self):
        """Test converting grams to ounces."""
        result = convert_units(100, "grams", "ounces")
        self.assertAlmostEqual(result, 3.5274, delta=0.01)

    def test_ounces_to_grams(self):
        """Test converting ounces to grams."""
        result = convert_units(3.5274, "ounces", "grams")
        self.assertAlmostEqual(result, 100, delta=1)

    def test_invalid_from_unit(self):
        """Test invalid source unit raises error."""
        with self.assertRaises(ValueError):
            convert_units(1, "invalid", "grams")

    def test_invalid_to_unit(self):
        """Test invalid target unit raises error."""
        with self.assertRaises(ValueError):
            convert_units(1, "grams", "invalid")

    def test_case_insensitive(self):
        """Test case insensitive unit names."""
        result1 = convert_units(1, "CUPS", "GRAMS", "beans")
        result2 = convert_units(1, "cups", "grams", "beans")
        self.assertEqual(result1, result2)


class TestCalculateCookingTime(unittest.TestCase):
    """Test cooking time calculation."""

    def test_basic_cooking_time(self):
        """Test basic cooking time calculation."""
        result = calculate_cooking_time("black_beans")
        self.assertIn("time_minutes", result)
        self.assertGreater(result["time_minutes"], 0)

    def test_soaked_adjustment(self):
        """Test soaked legume cooking time adjustment."""
        result_not_soaked = calculate_cooking_time("black_beans", soaked=False)
        result_soaked = calculate_cooking_time("black_beans", soaked=True)
        self.assertLess(result_soaked["time_minutes"], result_not_soaked["time_minutes"])

    def test_pressure_cooker_adjustment(self):
        """Test pressure cooker time adjustment."""
        result_stovetop = calculate_cooking_time("black_beans", pressure_cooker=False)
        result_pressure = calculate_cooking_time("black_beans", pressure_cooker=True)
        self.assertLess(result_pressure["time_minutes"], result_stovetop["time_minutes"])

    def test_altitude_adjustment(self):
        """Test altitude adjustment."""
        result_sea_level = calculate_cooking_time("black_beans", altitude_feet=0)
        result_high_altitude = calculate_cooking_time("black_beans", altitude_feet=5000)
        self.assertLess(result_sea_level["time_minutes"], result_high_altitude["time_minutes"])

    def test_invalid_legume(self):
        """Test invalid legume name."""
        result = calculate_cooking_time("nonexistent_legume")
        self.assertIn("error", result)

    def test_combined_adjustments(self):
        """Test multiple adjustments combined."""
        result = calculate_cooking_time(
            "black_beans",
            soaked=True,
            pressure_cooker=True,
            altitude_feet=3000
        )
        self.assertIn("time_minutes", result)
        self.assertGreater(result["time_minutes"], 0)


class TestCalculateServings(unittest.TestCase):
    """Test serving calculations."""

    def test_basic_servings(self):
        """Test basic serving calculation."""
        result = calculate_servings(75, 4)
        self.assertEqual(result["servings"], 4)
        self.assertIn("dry_grams", result)
        self.assertIn("cooked_grams_estimate", result)

    def test_scaling(self):
        """Test serving calculation scales properly."""
        result_2 = calculate_servings(75, 2)
        result_4 = calculate_servings(75, 4)
        self.assertEqual(result_4["dry_grams"], result_2["dry_grams"] * 2)


class TestSoakTimeCalculator(unittest.TestCase):
    """Test soak time calculator."""

    def test_regular_soak(self):
        """Test regular overnight soak."""
        result = soak_time_calculator("black_beans", quick_soak=False)
        self.assertIn("time_hours", result)
        self.assertEqual(result["time_hours"], 8)
        self.assertTrue(result["soak_required"])

    def test_quick_soak(self):
        """Test quick soak method."""
        result = soak_time_calculator("black_beans", quick_soak=True)
        self.assertIn("time_minutes", result)
        self.assertEqual(result["time_minutes"], 60)
        self.assertTrue(result["soak_required"])

    def test_no_soak_required(self):
        """Test legume that doesn't require soaking."""
        result = soak_time_calculator("red_lentils")
        self.assertFalse(result["soak_required"])

    def test_invalid_legume(self):
        """Test invalid legume name."""
        result = soak_time_calculator("nonexistent")
        self.assertIn("error", result)


class TestEstimateExpansion(unittest.TestCase):
    """Test expansion estimation."""

    def test_bean_expansion(self):
        """Test bean expansion ratio."""
        result = estimate_expansion("bean", 1)
        self.assertEqual(result, 2.5)

    def test_lentil_expansion(self):
        """Test lentil expansion ratio."""
        result = estimate_expansion("lentil", 1)
        self.assertEqual(result, 2.0)

    def test_soybean_expansion(self):
        """Test soybean expansion ratio."""
        result = estimate_expansion("soybean", 1)
        self.assertEqual(result, 3.0)

    def test_scaling(self):
        """Test expansion scales with amount."""
        result = estimate_expansion("bean", 2)
        self.assertEqual(result, 5.0)


if __name__ == "__main__":
    unittest.main()
