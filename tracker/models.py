from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional


@dataclass
class BlindBox:
    """Represents a single Popmart blind box/figure."""

    series: str
    character: str
    rarity: str = "normal"  # e.g. normal, hidden, secret
    purchased_on: Optional[date] = None
    price: Optional[float] = None
    store: Optional[str] = None
    is_duplicate: bool = False


@dataclass
class Collection:
    """A collection of Popmart blind boxes (e.g., a specific series)."""

    name: str
    boxes: List[BlindBox] = field(default_factory=list)

    def add_box(self, box: BlindBox) -> None:
        self.boxes.append(box)

    def owned_characters(self) -> List[str]:
        return sorted({box.character for box in self.boxes})

    def duplicates(self) -> List[BlindBox]:
        return [box for box in self.boxes if box.is_duplicate]

    def count_by_character(self, character: str) -> int:
        return sum(1 for box in self.boxes if box.character == character)
