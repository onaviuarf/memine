"""Tests for the nutrition module."""

import unittest
from legume.nutrition import NutritionInfo, get_nutrition_info, compare_nutrition


class TestNutritionInfo(unittest.TestCase):
    """Test NutritionInfo data class."""

    def setUp(self):
        """Set up test data."""
        self.nutrition = NutritionInfo(
            name="Test Legume",
            calories=150,
            protein=10.0,
            carbohydrates=25.0,
            fiber=8.0,
            fat=2.0,
            iron=3.5,
            calcium=50,
            magnesium=60,
            potassium=400
        )

    def test_nutrition_creation(self):
        """Test creating a NutritionInfo object."""
        self.assertEqual(self.nutrition.name, "Test Legume")
        self.assertEqual(self.nutrition.calories, 150)
        self.assertEqual(self.nutrition.protein, 10.0)

    def test_str_representation(self):
        """Test string representation."""
        result = str(self.nutrition)
        self.assertIn("Test Legume", result)
        self.assertIn("150", result)
        self.assertIn("10.0", result)

    def test_get_macros(self):
        """Test getting macronutrient breakdown."""
        macros = self.nutrition.get_macros()
        self.assertEqual(macros["protein"], 10.0)
        self.assertEqual(macros["carbohydrates"], 25.0)
        self.assertEqual(macros["fat"], 2.0)
        self.assertEqual(macros["fiber"], 8.0)

    def test_get_minerals(self):
        """Test getting mineral content."""
        minerals = self.nutrition.get_minerals()
        self.assertEqual(minerals["iron"], 3.5)
        self.assertEqual(minerals["calcium"], 50)
        self.assertEqual(minerals["magnesium"], 60)
        self.assertEqual(minerals["potassium"], 400)

    def test_get_vitamins(self):
        """Test getting vitamin content."""
        vitamins = self.nutrition.get_vitamins()
        self.assertIsNone(vitamins["folate"])
        self.assertIsNone(vitamins["vitamin_b6"])


class TestNutritionDatabase(unittest.TestCase):
    """Test nutrition database functions."""

    def test_get_nutrition_info_valid(self):
        """Test getting valid nutrition info."""
        info = get_nutrition_info("black_beans")
        self.assertIsNotNone(info)
        self.assertEqual(info.name, "Black Beans")
        self.assertGreater(info.protein, 0)

    def test_get_nutrition_info_invalid(self):
        """Test getting invalid nutrition info."""
        info = get_nutrition_info("nonexistent_legume")
        self.assertIsNone(info)

    def test_get_nutrition_info_case_insensitive(self):
        """Test case insensitive lookup."""
        info1 = get_nutrition_info("BLACK_BEANS")
        info2 = get_nutrition_info("black_beans")
        self.assertEqual(info1.name, info2.name)

    def test_get_nutrition_info_space_handling(self):
        """Test space handling in names."""
        info = get_nutrition_info("black beans")
        self.assertIsNotNone(info)
        self.assertEqual(info.name, "Black Beans")

    def test_compare_nutrition_valid(self):
        """Test comparing two valid legumes."""
        comparison = compare_nutrition("black_beans", "lentils")
        self.assertIsNotNone(comparison)
        self.assertIn("legume1", comparison)
        self.assertIn("legume2", comparison)
        self.assertIn("protein_diff", comparison)

    def test_compare_nutrition_invalid(self):
        """Test comparing with invalid legume."""
        comparison = compare_nutrition("black_beans", "nonexistent")
        self.assertIsNone(comparison)


if __name__ == "__main__":
    unittest.main()
