"""
Database of legumes with their properties.
"""

from typing import List, Optional, Dict
from .models import Legume, LegumeType, LegumeFamily


# Comprehensive legume database
LEGUME_DATABASE: Dict[str, Legume] = {
    "black_beans": Legume(
        name="Black Beans",
        scientific_name="Phaseolus vulgaris",
        legume_type=LegumeType.BEAN,
        family=LegumeFamily.FABACEAE,
        origin="Central and South America",
        colors=["black"],
        cooking_time_min=60,
        soak_required=True,
        protein_per_100g=8.9,
        fiber_per_100g=8.7,
        description="Small, shiny black beans popular in Latin American cuisine"
    ),
    "kidney_beans": Legume(
        name="Kidney Beans",
        scientific_name="Phaseolus vulgaris",
        legume_type=LegumeType.BEAN,
        family=LegumeFamily.FABACEAE,
        origin="Central America",
        colors=["red", "dark red"],
        cooking_time_min=90,
        soak_required=True,
        protein_per_100g=8.7,
        fiber_per_100g=6.4,
        description="Kidney-shaped beans commonly used in chili and stews"
    ),
    "chickpeas": Legume(
        name="Chickpeas",
        scientific_name="Cicer arietinum",
        legume_type=LegumeType.CHICKPEA,
        family=LegumeFamily.FABACEAE,
        origin="Middle East",
        colors=["beige", "tan", "green", "black"],
        cooking_time_min=120,
        soak_required=True,
        protein_per_100g=8.9,
        fiber_per_100g=7.6,
        description="Round, beige beans used in hummus and curries"
    ),
    "red_lentils": Legume(
        name="Red Lentils",
        scientific_name="Lens culinaris",
        legume_type=LegumeType.LENTIL,
        family=LegumeFamily.FABACEAE,
        origin="Mediterranean and Asia",
        colors=["red", "orange"],
        cooking_time_min=15,
        soak_required=False,
        protein_per_100g=9.0,
        fiber_per_100g=7.9,
        description="Small, quick-cooking lentils that break down when cooked"
    ),
    "green_lentils": Legume(
        name="Green Lentils",
        scientific_name="Lens culinaris",
        legume_type=LegumeType.LENTIL,
        family=LegumeFamily.FABACEAE,
        origin="Mediterranean and Asia",
        colors=["green", "brown"],
        cooking_time_min=25,
        soak_required=False,
        protein_per_100g=9.0,
        fiber_per_100g=7.9,
        description="Firm lentils that hold their shape well when cooked"
    ),
    "puy_lentils": Legume(
        name="Puy Lentils",
        scientific_name="Lens culinaris",
        legume_type=LegumeType.LENTIL,
        family=LegumeFamily.FABACEAE,
        origin="Le Puy, France",
        colors=["dark green", "blue-grey"],
        cooking_time_min=25,
        soak_required=False,
        protein_per_100g=9.0,
        fiber_per_100g=7.9,
        description="Premium French lentils with peppery flavor"
    ),
    "green_peas": Legume(
        name="Green Peas",
        scientific_name="Pisum sativum",
        legume_type=LegumeType.PEA,
        family=LegumeFamily.FABACEAE,
        origin="Mediterranean",
        colors=["green"],
        cooking_time_min=10,
        soak_required=False,
        protein_per_100g=5.4,
        fiber_per_100g=5.5,
        description="Sweet, tender peas commonly eaten fresh or frozen"
    ),
    "split_peas": Legume(
        name="Split Peas",
        scientific_name="Pisum sativum",
        legume_type=LegumeType.PEA,
        family=LegumeFamily.FABACEAE,
        origin="Mediterranean",
        colors=["yellow", "green"],
        cooking_time_min=45,
        soak_required=False,
        protein_per_100g=8.3,
        fiber_per_100g=8.3,
        description="Dried peas split in half, perfect for soups"
    ),
    "soybeans": Legume(
        name="Soybeans",
        scientific_name="Glycine max",
        legume_type=LegumeType.SOYBEAN,
        family=LegumeFamily.FABACEAE,
        origin="East Asia",
        colors=["yellow", "green", "black"],
        cooking_time_min=180,
        soak_required=True,
        protein_per_100g=16.6,
        fiber_per_100g=6.0,
        description="High-protein beans used for tofu, soy milk, and more"
    ),
    "edamame": Legume(
        name="Edamame",
        scientific_name="Glycine max",
        legume_type=LegumeType.SOYBEAN,
        family=LegumeFamily.FABACEAE,
        origin="East Asia",
        colors=["green"],
        cooking_time_min=5,
        soak_required=False,
        protein_per_100g=11.9,
        fiber_per_100g=5.2,
        description="Young soybeans harvested before hardening"
    ),
    "peanuts": Legume(
        name="Peanuts",
        scientific_name="Arachis hypogaea",
        legume_type=LegumeType.PEANUT,
        family=LegumeFamily.FABACEAE,
        origin="South America",
        colors=["brown", "tan"],
        cooking_time_min=None,
        soak_required=False,
        protein_per_100g=25.8,
        fiber_per_100g=8.5,
        description="Underground legume commonly eaten as a nut"
    ),
    "fava_beans": Legume(
        name="Fava Beans",
        scientific_name="Vicia faba",
        legume_type=LegumeType.FAVA_BEAN,
        family=LegumeFamily.FABACEAE,
        origin="Mediterranean",
        colors=["green", "brown"],
        cooking_time_min=45,
        soak_required=True,
        protein_per_100g=7.6,
        fiber_per_100g=5.4,
        description="Large, flat beans with a buttery texture"
    ),
    "mung_beans": Legume(
        name="Mung Beans",
        scientific_name="Vigna radiata",
        legume_type=LegumeType.MUNG_BEAN,
        family=LegumeFamily.FABACEAE,
        origin="India",
        colors=["green", "yellow"],
        cooking_time_min=45,
        soak_required=True,
        protein_per_100g=7.0,
        fiber_per_100g=7.6,
        description="Small green beans commonly sprouted"
    ),
    "black_eyed_peas": Legume(
        name="Black-Eyed Peas",
        scientific_name="Vigna unguiculata",
        legume_type=LegumeType.BLACK_EYED_PEA,
        family=LegumeFamily.FABACEAE,
        origin="West Africa",
        colors=["white", "cream"],
        cooking_time_min=60,
        soak_required=True,
        protein_per_100g=7.7,
        fiber_per_100g=6.5,
        description="Cream-colored beans with distinctive black spot"
    ),
    "pinto_beans": Legume(
        name="Pinto Beans",
        scientific_name="Phaseolus vulgaris",
        legume_type=LegumeType.BEAN,
        family=LegumeFamily.FABACEAE,
        origin="Mexico",
        colors=["beige", "brown", "speckled"],
        cooking_time_min=90,
        soak_required=True,
        protein_per_100g=9.0,
        fiber_per_100g=9.0,
        description="Speckled beans that turn pink when cooked"
    ),
    "navy_beans": Legume(
        name="Navy Beans",
        scientific_name="Phaseolus vulgaris",
        legume_type=LegumeType.BEAN,
        family=LegumeFamily.FABACEAE,
        origin="South America",
        colors=["white"],
        cooking_time_min=90,
        soak_required=True,
        protein_per_100g=8.2,
        fiber_per_100g=10.5,
        description="Small white beans used in baked beans"
    ),
    "lima_beans": Legume(
        name="Lima Beans",
        scientific_name="Phaseolus lunatus",
        legume_type=LegumeType.BEAN,
        family=LegumeFamily.FABACEAE,
        origin="Central America",
        colors=["white", "green", "speckled"],
        cooking_time_min=75,
        soak_required=True,
        protein_per_100g=7.8,
        fiber_per_100g=7.0,
        description="Flat, buttery beans also known as butter beans"
    ),
}


def get_legume(name: str) -> Optional[Legume]:
    """
    Get a legume by name from the database.

    Args:
        name: Name of the legume (e.g., 'black_beans', 'chickpeas')

    Returns:
        Legume object or None if not found
    """
    return LEGUME_DATABASE.get(name.lower().replace(" ", "_").replace("-", "_"))


def search_legumes(
    legume_type: Optional[LegumeType] = None,
    min_protein: Optional[float] = None,
    max_cooking_time: Optional[int] = None,
    no_soak: bool = False,
    color: Optional[str] = None
) -> List[Legume]:
    """
    Search for legumes based on various criteria.

    Args:
        legume_type: Filter by type of legume
        min_protein: Minimum protein content per 100g
        max_cooking_time: Maximum cooking time in minutes
        no_soak: Only return legumes that don't require soaking
        color: Filter by color

    Returns:
        List of matching Legume objects
    """
    results = list(LEGUME_DATABASE.values())

    if legume_type:
        results = [l for l in results if l.legume_type == legume_type]

    if min_protein is not None:
        results = [l for l in results if l.protein_per_100g and l.protein_per_100g >= min_protein]

    if max_cooking_time is not None:
        results = [l for l in results if l.cooking_time_min and l.cooking_time_min <= max_cooking_time]

    if no_soak:
        results = [l for l in results if not l.soak_required]

    if color:
        results = [l for l in results if color.lower() in [c.lower() for c in l.colors]]

    return results


def list_all_legumes() -> List[str]:
    """Get a list of all legume names in the database."""
    return sorted(LEGUME_DATABASE.keys())


def get_legumes_by_type(legume_type: LegumeType) -> List[Legume]:
    """Get all legumes of a specific type."""
    return [l for l in LEGUME_DATABASE.values() if l.legume_type == legume_type]
