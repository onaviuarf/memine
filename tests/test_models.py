"""Tests for the models module."""

import unittest
from legume.models import Legume, LegumeType, LegumeFamily


class TestLegumeModel(unittest.TestCase):
    """Test the Legume data model."""

    def setUp(self):
        """Set up test data."""
        self.legume = Legume(
            name="Test Bean",
            scientific_name="Testus beanus",
            legume_type=LegumeType.BEAN,
            family=LegumeFamily.FABACEAE,
            colors=["black", "red"],
            cooking_time_min=60,
            soak_required=True,
            protein_per_100g=25.0,
            fiber_per_100g=10.0
        )

    def test_legume_creation(self):
        """Test creating a Legume object."""
        self.assertEqual(self.legume.name, "Test Bean")
        self.assertEqual(self.legume.scientific_name, "Testus beanus")
        self.assertEqual(self.legume.legume_type, LegumeType.BEAN)

    def test_str_representation(self):
        """Test string representation."""
        result = str(self.legume)
        self.assertIn("Test Bean", result)
        self.assertIn("Testus beanus", result)

    def test_repr_representation(self):
        """Test repr representation."""
        result = repr(self.legume)
        self.assertIn("Test Bean", result)
        self.assertIn("bean", result)

    def test_requires_soaking(self):
        """Test soaking requirement property."""
        self.assertTrue(self.legume.requires_soaking)

        no_soak_legume = Legume(
            name="No Soak",
            scientific_name="Nosoak test",
            legume_type=LegumeType.LENTIL,
            soak_required=False
        )
        self.assertFalse(no_soak_legume.requires_soaking)

    def test_is_high_protein(self):
        """Test high protein property."""
        self.assertTrue(self.legume.is_high_protein)

        low_protein_legume = Legume(
            name="Low Protein",
            scientific_name="Low protein test",
            legume_type=LegumeType.PEA,
            protein_per_100g=15.0
        )
        self.assertFalse(low_protein_legume.is_high_protein)

    def test_cooking_instructions(self):
        """Test cooking instructions generation."""
        instructions = self.legume.get_cooking_instructions()
        self.assertIn("Soak overnight", instructions)
        self.assertIn("60 minutes", instructions)


class TestLegumeType(unittest.TestCase):
    """Test LegumeType enum."""

    def test_enum_values(self):
        """Test enum has expected values."""
        self.assertEqual(LegumeType.BEAN.value, "bean")
        self.assertEqual(LegumeType.LENTIL.value, "lentil")
        self.assertEqual(LegumeType.CHICKPEA.value, "chickpea")


class TestLegumeFamily(unittest.TestCase):
    """Test LegumeFamily enum."""

    def test_enum_values(self):
        """Test enum has expected values."""
        self.assertEqual(LegumeFamily.FABACEAE.value, "Fabaceae")


if __name__ == "__main__":
    unittest.main()
