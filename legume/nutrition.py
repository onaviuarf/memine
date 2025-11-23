"""
Nutritional information for legumes.
"""

from dataclasses import dataclass
from typing import Optional, Dict


@dataclass
class NutritionInfo:
    """
    Nutritional information per 100g of cooked legume.

    All values are in grams unless otherwise specified.
    """
    name: str
    calories: float  # kcal
    protein: float  # g
    carbohydrates: float  # g
    fiber: float  # g
    fat: float  # g
    iron: Optional[float] = None  # mg
    calcium: Optional[float] = None  # mg
    magnesium: Optional[float] = None  # mg
    potassium: Optional[float] = None  # mg
    folate: Optional[float] = None  # mcg
    vitamin_b6: Optional[float] = None  # mg

    def __str__(self) -> str:
        return f"{self.name} - {self.calories} kcal, {self.protein}g protein"

    def get_macros(self) -> Dict[str, float]:
        """Get macronutrient breakdown."""
        return {
            "protein": self.protein,
            "carbohydrates": self.carbohydrates,
            "fat": self.fat,
            "fiber": self.fiber
        }

    def get_minerals(self) -> Dict[str, Optional[float]]:
        """Get mineral content."""
        return {
            "iron": self.iron,
            "calcium": self.calcium,
            "magnesium": self.magnesium,
            "potassium": self.potassium
        }

    def get_vitamins(self) -> Dict[str, Optional[float]]:
        """Get vitamin content."""
        return {
            "folate": self.folate,
            "vitamin_b6": self.vitamin_b6
        }


# Nutritional database (values per 100g cooked)
NUTRITION_DATABASE: Dict[str, NutritionInfo] = {
    "black_beans": NutritionInfo(
        name="Black Beans",
        calories=132,
        protein=8.9,
        carbohydrates=23.7,
        fiber=8.7,
        fat=0.5,
        iron=2.1,
        calcium=27,
        magnesium=70,
        potassium=355,
        folate=149
    ),
    "kidney_beans": NutritionInfo(
        name="Kidney Beans",
        calories=127,
        protein=8.7,
        carbohydrates=22.8,
        fiber=6.4,
        fat=0.5,
        iron=2.9,
        calcium=28,
        magnesium=45,
        potassium=403,
        folate=130
    ),
    "chickpeas": NutritionInfo(
        name="Chickpeas",
        calories=164,
        protein=8.9,
        carbohydrates=27.4,
        fiber=7.6,
        fat=2.6,
        iron=2.9,
        calcium=49,
        magnesium=48,
        potassium=291,
        folate=172
    ),
    "lentils": NutritionInfo(
        name="Lentils",
        calories=116,
        protein=9.0,
        carbohydrates=20.1,
        fiber=7.9,
        fat=0.4,
        iron=3.3,
        calcium=19,
        magnesium=36,
        potassium=369,
        folate=181
    ),
    "green_peas": NutritionInfo(
        name="Green Peas",
        calories=84,
        protein=5.4,
        carbohydrates=15.6,
        fiber=5.5,
        fat=0.2,
        iron=1.5,
        calcium=27,
        magnesium=39,
        potassium=271,
        folate=65
    ),
    "soybeans": NutritionInfo(
        name="Soybeans",
        calories=173,
        protein=16.6,
        carbohydrates=9.9,
        fiber=6.0,
        fat=9.0,
        iron=5.1,
        calcium=102,
        magnesium=86,
        potassium=515,
        folate=165
    ),
    "pinto_beans": NutritionInfo(
        name="Pinto Beans",
        calories=143,
        protein=9.0,
        carbohydrates=26.2,
        fiber=9.0,
        fat=0.7,
        iron=2.1,
        calcium=46,
        magnesium=50,
        potassium=436,
        folate=172
    ),
}


def get_nutrition_info(legume_name: str) -> Optional[NutritionInfo]:
    """
    Get nutritional information for a specific legume.

    Args:
        legume_name: Name of the legume (e.g., 'black_beans', 'lentils')

    Returns:
        NutritionInfo object or None if not found
    """
    return NUTRITION_DATABASE.get(legume_name.lower().replace(" ", "_"))


def compare_nutrition(legume1: str, legume2: str) -> Optional[Dict[str, any]]:
    """
    Compare nutritional values between two legumes.

    Args:
        legume1: Name of first legume
        legume2: Name of second legume

    Returns:
        Dictionary with comparison results or None if either legume not found
    """
    info1 = get_nutrition_info(legume1)
    info2 = get_nutrition_info(legume2)

    if not info1 or not info2:
        return None

    return {
        "legume1": info1.name,
        "legume2": info2.name,
        "calories_diff": info1.calories - info2.calories,
        "protein_diff": info1.protein - info2.protein,
        "fiber_diff": info1.fiber - info2.fiber,
        "higher_protein": info1.name if info1.protein > info2.protein else info2.name,
        "higher_fiber": info1.name if info1.fiber > info2.fiber else info2.name,
    }
