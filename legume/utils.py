"""
Utility functions for the Legume library.
"""

from typing import Union, Dict


# Conversion constants
CUPS_TO_GRAMS = {
    "beans": 184,  # Average for dried beans
    "lentils": 192,
    "peas": 200,
}

GRAMS_TO_OUNCES = 0.035274


def convert_units(
    amount: float,
    from_unit: str,
    to_unit: str,
    legume_type: str = "beans"
) -> float:
    """
    Convert between different measurement units for legumes.

    Args:
        amount: Amount to convert
        from_unit: Source unit ('cups', 'grams', 'ounces')
        to_unit: Target unit ('cups', 'grams', 'ounces')
        legume_type: Type of legume for cup conversions

    Returns:
        Converted amount

    Raises:
        ValueError: If units are not supported
    """
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    legume_type = legume_type.lower()

    # Normalize to grams first
    if from_unit == "cups":
        conversion_factor = CUPS_TO_GRAMS.get(legume_type, CUPS_TO_GRAMS["beans"])
        grams = amount * conversion_factor
    elif from_unit == "grams":
        grams = amount
    elif from_unit == "ounces":
        grams = amount / GRAMS_TO_OUNCES
    else:
        raise ValueError(f"Unsupported source unit: {from_unit}")

    # Convert from grams to target unit
    if to_unit == "grams":
        return grams
    elif to_unit == "cups":
        conversion_factor = CUPS_TO_GRAMS.get(legume_type, CUPS_TO_GRAMS["beans"])
        return grams / conversion_factor
    elif to_unit == "ounces":
        return grams * GRAMS_TO_OUNCES
    else:
        raise ValueError(f"Unsupported target unit: {to_unit}")


def calculate_cooking_time(
    legume_name: str,
    soaked: bool = False,
    pressure_cooker: bool = False,
    altitude_feet: int = 0
) -> Dict[str, Union[int, str]]:
    """
    Calculate cooking time for a legume based on various factors.

    Args:
        legume_name: Name of the legume
        soaked: Whether the legume has been pre-soaked
        pressure_cooker: Whether using a pressure cooker
        altitude_feet: Altitude in feet (affects cooking time)

    Returns:
        Dictionary with cooking time information
    """
    from .database import get_legume

    legume = get_legume(legume_name)
    if not legume or not legume.cooking_time_min:
        return {
            "error": f"Cooking time not available for {legume_name}",
            "time_minutes": 0
        }

    base_time = legume.cooking_time_min

    # Adjust for soaking
    if soaked and legume.soak_required:
        base_time = int(base_time * 0.7)  # Soaking reduces time by ~30%

    # Adjust for pressure cooker
    if pressure_cooker:
        base_time = int(base_time * 0.33)  # Pressure cooking reduces time by ~67%

    # Adjust for altitude (add 5% per 1000 feet)
    if altitude_feet > 0:
        altitude_factor = 1 + (altitude_feet / 1000 * 0.05)
        base_time = int(base_time * altitude_factor)

    method = "pressure cooker" if pressure_cooker else "stovetop"
    soak_status = "pre-soaked" if soaked else "not soaked"

    return {
        "legume": legume.name,
        "time_minutes": base_time,
        "method": method,
        "soak_status": soak_status,
        "altitude_feet": altitude_feet,
        "instructions": f"Cook {legume.name} ({soak_status}) for {base_time} minutes using {method}"
    }


def calculate_servings(
    grams_dry: float,
    servings_desired: int = 4
) -> Dict[str, float]:
    """
    Calculate dry legume amount needed for desired servings.

    Args:
        grams_dry: Grams of dry legumes per serving (typically 60-80g)
        servings_desired: Number of servings needed

    Returns:
        Dictionary with serving calculations
    """
    typical_serving = 75  # grams dry per person
    total_dry = servings_desired * typical_serving
    total_cooked = total_dry * 2.5  # Legumes roughly 2.5x when cooked

    return {
        "servings": servings_desired,
        "dry_grams": total_dry,
        "dry_cups": convert_units(total_dry, "grams", "cups"),
        "cooked_grams_estimate": total_cooked,
        "cooked_cups_estimate": convert_units(total_cooked, "grams", "cups")
    }


def soak_time_calculator(legume_name: str, quick_soak: bool = False) -> Dict[str, Union[str, int]]:
    """
    Calculate soaking time for a legume.

    Args:
        legume_name: Name of the legume
        quick_soak: Whether to use quick soak method

    Returns:
        Dictionary with soaking instructions
    """
    from .database import get_legume

    legume = get_legume(legume_name)
    if not legume:
        return {"error": f"Legume not found: {legume_name}"}

    if not legume.soak_required:
        return {
            "legume": legume.name,
            "soak_required": False,
            "instructions": f"{legume.name} does not require soaking"
        }

    if quick_soak:
        return {
            "legume": legume.name,
            "soak_required": True,
            "method": "Quick soak",
            "time_minutes": 60,
            "instructions": f"Boil {legume.name} for 2-3 minutes, then let stand covered for 1 hour"
        }
    else:
        return {
            "legume": legume.name,
            "soak_required": True,
            "method": "Overnight soak",
            "time_hours": 8,
            "instructions": f"Cover {legume.name} with water and soak for 8-12 hours or overnight"
        }


def estimate_expansion(legume_type: str, dry_amount: float, unit: str = "cups") -> float:
    """
    Estimate how much legumes will expand when cooked.

    Args:
        legume_type: Type of legume
        dry_amount: Amount of dry legumes
        unit: Unit of measurement

    Returns:
        Estimated cooked amount
    """
    # Expansion ratios
    expansion_ratios = {
        "bean": 2.5,
        "lentil": 2.0,
        "pea": 2.0,
        "chickpea": 2.5,
        "soybean": 3.0,
    }

    ratio = expansion_ratios.get(legume_type.lower(), 2.5)
    return dry_amount * ratio
