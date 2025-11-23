"""Tests for the database module."""

import unittest
from legume.database import (
    get_legume,
    search_legumes,
    list_all_legumes,
    get_legumes_by_type,
    LEGUME_DATABASE
)
from legume.models import LegumeType


class TestDatabaseFunctions(unittest.TestCase):
    """Test database access functions."""

    def test_get_legume_valid(self):
        """Test getting a valid legume."""
        legume = get_legume("black_beans")
        self.assertIsNotNone(legume)
        self.assertEqual(legume.name, "Black Beans")

    def test_get_legume_invalid(self):
        """Test getting an invalid legume."""
        legume = get_legume("nonexistent_legume")
        self.assertIsNone(legume)

    def test_get_legume_case_insensitive(self):
        """Test case insensitive lookup."""
        legume1 = get_legume("BLACK_BEANS")
        legume2 = get_legume("black_beans")
        self.assertEqual(legume1.name, legume2.name)

    def test_get_legume_space_handling(self):
        """Test space and hyphen handling."""
        legume1 = get_legume("black_beans")
        legume2 = get_legume("black beans")
        legume3 = get_legume("black-beans")
        self.assertEqual(legume1.name, legume2.name)
        self.assertEqual(legume1.name, legume3.name)

    def test_list_all_legumes(self):
        """Test listing all legumes."""
        legumes = list_all_legumes()
        self.assertIsInstance(legumes, list)
        self.assertGreater(len(legumes), 0)
        self.assertIn("black_beans", legumes)
        self.assertIn("lentils" in legumes or "red_lentils" in legumes or "green_lentils" in legumes, True)

    def test_get_legumes_by_type(self):
        """Test getting legumes by type."""
        beans = get_legumes_by_type(LegumeType.BEAN)
        self.assertGreater(len(beans), 0)
        for bean in beans:
            self.assertEqual(bean.legume_type, LegumeType.BEAN)

        lentils = get_legumes_by_type(LegumeType.LENTIL)
        self.assertGreater(len(lentils), 0)
        for lentil in lentils:
            self.assertEqual(lentil.legume_type, LegumeType.LENTIL)


class TestSearchLegumes(unittest.TestCase):
    """Test legume search functionality."""

    def test_search_all(self):
        """Test search with no filters."""
        results = search_legumes()
        self.assertEqual(len(results), len(LEGUME_DATABASE))

    def test_search_by_type(self):
        """Test search by legume type."""
        results = search_legumes(legume_type=LegumeType.BEAN)
        self.assertGreater(len(results), 0)
        for result in results:
            self.assertEqual(result.legume_type, LegumeType.BEAN)

    def test_search_by_protein(self):
        """Test search by minimum protein."""
        results = search_legumes(min_protein=9.0)
        self.assertGreater(len(results), 0)
        for result in results:
            self.assertIsNotNone(result.protein_per_100g)
            self.assertGreaterEqual(result.protein_per_100g, 9.0)

    def test_search_by_cooking_time(self):
        """Test search by maximum cooking time."""
        results = search_legumes(max_cooking_time=30)
        self.assertGreater(len(results), 0)
        for result in results:
            self.assertIsNotNone(result.cooking_time_min)
            self.assertLessEqual(result.cooking_time_min, 30)

    def test_search_no_soak(self):
        """Test search for legumes that don't require soaking."""
        results = search_legumes(no_soak=True)
        self.assertGreater(len(results), 0)
        for result in results:
            self.assertFalse(result.soak_required)

    def test_search_by_color(self):
        """Test search by color."""
        results = search_legumes(color="black")
        self.assertGreater(len(results), 0)
        for result in results:
            colors_lower = [c.lower() for c in result.colors]
            self.assertIn("black", colors_lower)

    def test_search_combined_filters(self):
        """Test search with multiple filters."""
        results = search_legumes(
            legume_type=LegumeType.LENTIL,
            no_soak=True,
            max_cooking_time=30
        )
        for result in results:
            self.assertEqual(result.legume_type, LegumeType.LENTIL)
            self.assertFalse(result.soak_required)
            self.assertLessEqual(result.cooking_time_min, 30)


if __name__ == "__main__":
    unittest.main()
