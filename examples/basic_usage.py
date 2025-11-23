"""
Basic usage examples for the Legume library.
"""

from legume import (
    get_legume,
    search_legumes,
    get_nutrition_info,
    convert_units,
    calculate_cooking_time,
    LegumeType
)


def example_get_legume():
    """Example: Getting a specific legume."""
    print("=" * 60)
    print("EXAMPLE 1: Getting a specific legume")
    print("=" * 60)

    black_beans = get_legume("black_beans")
    if black_beans:
        print(f"\nName: {black_beans.name}")
        print(f"Scientific Name: {black_beans.scientific_name}")
        print(f"Type: {black_beans.legume_type.value}")
        print(f"Origin: {black_beans.origin}")
        print(f"Colors: {', '.join(black_beans.colors)}")
        print(f"Protein per 100g: {black_beans.protein_per_100g}g")
        print(f"Fiber per 100g: {black_beans.fiber_per_100g}g")
        print(f"High Protein: {black_beans.is_high_protein}")
        print(f"\nCooking Instructions:")
        print(black_beans.get_cooking_instructions())


def example_search_legumes():
    """Example: Searching for legumes."""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Searching for legumes")
    print("=" * 60)

    # Find all lentils
    print("\nAll lentils:")
    lentils = search_legumes(legume_type=LegumeType.LENTIL)
    for lentil in lentils:
        print(f"  - {lentil.name}")

    # Find quick-cooking legumes that don't need soaking
    print("\nQuick-cooking legumes (≤30 min, no soaking):")
    quick_legumes = search_legumes(max_cooking_time=30, no_soak=True)
    for legume in quick_legumes:
        print(f"  - {legume.name}: {legume.cooking_time_min} minutes")

    # Find high-protein legumes
    print("\nHigh-protein legumes (≥9g per 100g):")
    high_protein = search_legumes(min_protein=9.0)
    for legume in high_protein:
        print(f"  - {legume.name}: {legume.protein_per_100g}g protein")


def example_nutrition():
    """Example: Getting nutritional information."""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Nutritional information")
    print("=" * 60)

    chickpeas = get_nutrition_info("chickpeas")
    if chickpeas:
        print(f"\nNutrition for {chickpeas.name} (per 100g cooked):")
        print(f"Calories: {chickpeas.calories} kcal")
        print(f"\nMacronutrients:")
        for name, value in chickpeas.get_macros().items():
            print(f"  {name.capitalize()}: {value}g")

        print(f"\nMinerals:")
        for name, value in chickpeas.get_minerals().items():
            if value:
                unit = "mg" if name != "potassium" else "mg"
                print(f"  {name.capitalize()}: {value}{unit}")


def example_cooking_time():
    """Example: Calculating cooking time."""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Calculating cooking time")
    print("=" * 60)

    # Regular cooking
    print("\nRegular stovetop cooking (not soaked):")
    result = calculate_cooking_time("kidney_beans", soaked=False)
    print(f"  {result['instructions']}")

    # Pre-soaked
    print("\nWith pre-soaking:")
    result = calculate_cooking_time("kidney_beans", soaked=True)
    print(f"  {result['instructions']}")

    # Pressure cooker
    print("\nUsing pressure cooker (pre-soaked):")
    result = calculate_cooking_time("kidney_beans", soaked=True, pressure_cooker=True)
    print(f"  {result['instructions']}")


def example_unit_conversion():
    """Example: Converting units."""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Unit conversions")
    print("=" * 60)

    # Convert cups to grams
    cups = 1
    grams = convert_units(cups, "cups", "grams", "beans")
    print(f"\n{cups} cup of beans = {grams:.0f}g")

    # Convert grams to ounces
    grams = 200
    ounces = convert_units(grams, "grams", "ounces")
    print(f"{grams}g = {ounces:.2f} ounces")


def main():
    """Run all examples."""
    example_get_legume()
    example_search_legumes()
    example_nutrition()
    example_cooking_time()
    example_unit_conversion()

    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
