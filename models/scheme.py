"""
Scheme dataclass and related models.
"""

from dataclasses import dataclass, field
from typing import Optional, Set


@dataclass
class Scheme:
    """Scholarship scheme model."""

    scheme_id: str
    name: str
    benefit_type: str  # "TUITION_WAIVER" or "STIPEND"
    benefit_value: float
    official_go: str
    source_url: str
    max_income: float = float("inf")
    min_marks: float = 0.0
    allowed_communities: Set[str] = field(default_factory=set)
    req_govt_school: bool = False
    req_female: bool = False
    req_first_graduate: bool = False
    req_disability: bool = False

    def to_dict(self) -> dict:
        """Convert scheme to dictionary."""
        return {
            "scheme_id": self.scheme_id,
            "name": self.name,
            "benefit_type": self.benefit_type,
            "benefit_value": self.benefit_value,
            "official_go": self.official_go,
            "source_url": self.source_url,
            "max_income": self.max_income,
            "min_marks": self.min_marks,
            "allowed_communities": list(self.allowed_communities),
            "req_govt_school": self.req_govt_school,
            "req_female": self.req_female,
            "req_first_graduate": self.req_first_graduate,
            "req_disability": self.req_disability,
        }

    def __hash__(self):
        return hash(self.scheme_id)

    def __eq__(self, other):
        if isinstance(other, Scheme):
            return self.scheme_id == other.scheme_id
        return False
