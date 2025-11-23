# Legume 🫘

A comprehensive Python library for working with legumes (beans, lentils, peas, and more).

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Features

- **Comprehensive Legume Database**: Information on 17+ common legumes including beans, lentils, peas, chickpeas, and soybeans
- **Nutritional Information**: Detailed nutritional data (calories, protein, fiber, minerals, vitamins)
- **Smart Search**: Filter legumes by type, protein content, cooking time, color, and more
- **Cooking Utilities**: Calculate cooking times, soaking times, and serving sizes
- **Unit Conversions**: Convert between cups, grams, and ounces
- **Type-Safe**: Built with dataclasses and enums for better code reliability

## Installation

```bash
pip install legume
```

Or install from source:

```bash
git clone https://github.com/yourusername/legume.git
cd legume
pip install -e .
```

## Quick Start

```python
from legume import get_legume, search_legumes, get_nutrition_info, LegumeType

# Get information about a specific legume
black_beans = get_legume("black_beans")
print(f"{black_beans.name}: {black_beans.description}")
print(f"Protein: {black_beans.protein_per_100g}g per 100g")

# Search for quick-cooking legumes
quick_legumes = search_legumes(max_cooking_time=30, no_soak=True)
for legume in quick_legumes:
    print(f"{legume.name} - {legume.cooking_time_min} minutes")

# Get nutritional information
nutrition = get_nutrition_info("lentils")
print(f"Calories: {nutrition.calories} kcal per 100g")
print(f"Protein: {nutrition.protein}g, Fiber: {nutrition.fiber}g")
```

## Usage Examples

### Working with Legumes

```python
from legume import get_legume, search_legumes, LegumeType

# Get a specific legume
chickpeas = get_legume("chickpeas")
print(f"Scientific name: {chickpeas.scientific_name}")
print(f"Origin: {chickpeas.origin}")
print(f"Colors: {', '.join(chickpeas.colors)}")
print(chickpeas.get_cooking_instructions())

# Search by type
all_lentils = search_legumes(legume_type=LegumeType.LENTIL)

# Search by protein content
high_protein = search_legumes(min_protein=9.0)

# Search by multiple criteria
quick_and_healthy = search_legumes(
    no_soak=True,
    max_cooking_time=30,
    min_protein=8.0
)
```

### Nutritional Information

```python
from legume import get_nutrition_info, compare_nutrition

# Get detailed nutrition
nutrition = get_nutrition_info("black_beans")
macros = nutrition.get_macros()
minerals = nutrition.get_minerals()
vitamins = nutrition.get_vitamins()

print(f"Macronutrients: {macros}")
print(f"Iron: {minerals['iron']}mg")
print(f"Folate: {vitamins['folate']}mcg")

# Compare two legumes
comparison = compare_nutrition("black_beans", "lentils")
print(f"Higher protein: {comparison['higher_protein']}")
print(f"Higher fiber: {comparison['higher_fiber']}")
```

### Cooking Utilities

```python
from legume import calculate_cooking_time, soak_time_calculator, calculate_servings

# Calculate cooking time with various factors
cooking_info = calculate_cooking_time(
    "kidney_beans",
    soaked=True,
    pressure_cooker=True,
    altitude_feet=5000
)
print(cooking_info["instructions"])

# Get soaking instructions
soak_info = soak_time_calculator("pinto_beans", quick_soak=False)
print(soak_info["instructions"])

# Calculate servings
servings = calculate_servings(grams_dry=75, servings_desired=6)
print(f"Need {servings['dry_grams']}g dry legumes")
print(f"Will yield ~{servings['cooked_grams_estimate']}g cooked")
```

### Unit Conversions

```python
from legume import convert_units

# Convert cups to grams
grams = convert_units(2, "cups", "grams", "beans")
print(f"2 cups of beans = {grams}g")

# Convert grams to ounces
ounces = convert_units(250, "grams", "ounces")
print(f"250g = {ounces:.2f} oz")
```

## API Reference

### Models

- **`Legume`**: Main data model representing a legume
- **`LegumeType`**: Enum of legume types (BEAN, LENTIL, PEA, etc.)
- **`LegumeFamily`**: Enum of botanical families
- **`NutritionInfo`**: Nutritional data per 100g

### Database Functions

- **`get_legume(name: str)`**: Get a legume by name
- **`search_legumes(...)`**: Search with filters (type, protein, cooking time, etc.)
- **`list_all_legumes()`**: Get list of all legume names
- **`get_legumes_by_type(type: LegumeType)`**: Get all legumes of a specific type

### Nutrition Functions

- **`get_nutrition_info(name: str)`**: Get nutritional information
- **`compare_nutrition(legume1: str, legume2: str)`**: Compare two legumes

### Utility Functions

- **`convert_units(amount, from_unit, to_unit, legume_type)`**: Convert measurement units
- **`calculate_cooking_time(name, soaked, pressure_cooker, altitude_feet)`**: Calculate cooking time
- **`calculate_servings(grams_dry, servings_desired)`**: Calculate serving amounts
- **`soak_time_calculator(name, quick_soak)`**: Get soaking instructions
- **`estimate_expansion(legume_type, dry_amount, unit)`**: Estimate expansion when cooked

## Available Legumes

The library includes detailed information for:

- **Beans**: Black Beans, Kidney Beans, Pinto Beans, Navy Beans, Lima Beans, Fava Beans, Mung Beans
- **Lentils**: Red Lentils, Green Lentils, Puy Lentils
- **Peas**: Green Peas, Split Peas, Black-Eyed Peas
- **Chickpeas** (Garbanzo Beans)
- **Soybeans**: Soybeans, Edamame
- **Peanuts**

Each legume includes:
- Common and scientific names
- Origin and history
- Colors and varieties
- Cooking times and methods
- Soaking requirements
- Protein and fiber content
- Detailed nutritional information

## Development

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/yourusername/legume.git
cd legume

# Install development dependencies
pip install -r requirements-dev.txt

# Install in editable mode
pip install -e .
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=legume --cov-report=html

# Run specific test file
pytest tests/test_database.py
```

### Code Style

```bash
# Format code with black
black legume tests

# Check with flake8
flake8 legume tests

# Type checking with mypy
mypy legume
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Nutritional data sourced from USDA FoodData Central
- Inspired by the need for a comprehensive legume reference library

## Support

If you have any questions or issues, please open an issue on GitHub.

---

Made with ❤️ for legume lovers everywhere