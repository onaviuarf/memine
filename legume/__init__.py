"""
Legume - A comprehensive Python library for working with legumes.

This library provides data structures, nutritional information, and utilities
for working with various types of legumes including beans, lentils, peas, and more.
"""

__version__ = "0.1.0"
__author__ = "Python Legume Library Contributors"

from .models import Legume, LegumeType, LegumeFamily
from .nutrition import NutritionInfo, get_nutrition_info
from .database import LEGUME_DATABASE, get_legume, search_legumes
from .utils import convert_units, calculate_cooking_time

__all__ = [
    "Legume",
    "LegumeType",
    "LegumeFamily",
    "NutritionInfo",
    "get_nutrition_info",
    "LEGUME_DATABASE",
    "get_legume",
    "search_legumes",
    "convert_units",
    "calculate_cooking_time",
]
