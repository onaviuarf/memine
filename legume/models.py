"""
Core data models for the Legume library.
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import Optional, List


class LegumeFamily(Enum):
    """Botanical families of legumes."""
    FABACEAE = "Fabaceae"
    CAESALPINIOIDEAE = "Caesalpinioideae"
    MIMOSOIDEAE = "Mimosoideae"
    FABOIDEAE = "Faboideae"


class LegumeType(Enum):
    """Common types of legumes."""
    BEAN = "bean"
    LENTIL = "lentil"
    PEA = "pea"
    CHICKPEA = "chickpea"
    SOYBEAN = "soybean"
    PEANUT = "peanut"
    LUPINE = "lupine"
    FAVA_BEAN = "fava_bean"
    MUNG_BEAN = "mung_bean"
    BLACK_EYED_PEA = "black_eyed_pea"


@dataclass
class Legume:
    """
    Represents a legume with its properties and characteristics.

    Attributes:
        name: Common name of the legume
        scientific_name: Scientific/botanical name
        legume_type: Type classification
        family: Botanical family
        origin: Geographic origin
        colors: Common colors
        cooking_time_min: Minimum cooking time in minutes
        soak_required: Whether soaking is required before cooking
        protein_per_100g: Protein content per 100g
        fiber_per_100g: Fiber content per 100g
        description: Brief description
    """
    name: str
    scientific_name: str
    legume_type: LegumeType
    family: LegumeFamily = LegumeFamily.FABACEAE
    origin: Optional[str] = None
    colors: List[str] = field(default_factory=list)
    cooking_time_min: Optional[int] = None
    soak_required: bool = True
    protein_per_100g: Optional[float] = None
    fiber_per_100g: Optional[float] = None
    description: Optional[str] = None

    def __str__(self) -> str:
        return f"{self.name} ({self.scientific_name})"

    def __repr__(self) -> str:
        return f"Legume(name='{self.name}', type={self.legume_type.value})"

    @property
    def requires_soaking(self) -> bool:
        """Check if the legume requires soaking."""
        return self.soak_required

    @property
    def is_high_protein(self) -> bool:
        """Check if the legume is high in protein (>20g per 100g)."""
        return self.protein_per_100g is not None and self.protein_per_100g > 20

    def get_cooking_instructions(self) -> str:
        """Get basic cooking instructions."""
        soak_text = "Soak overnight before cooking." if self.soak_required else "No soaking required."
        cook_text = f"Cook for approximately {self.cooking_time_min} minutes." if self.cooking_time_min else "Cook until tender."
        return f"{soak_text} {cook_text}"
