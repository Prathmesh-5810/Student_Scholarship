"""
StudentProfile dataclass and related models.
"""

from dataclasses import dataclass, field
from typing import Optional, Set


@dataclass
class StudentProfile:
    """Normalized student profile for scholarship evaluation."""

    gender: Optional[str] = None                  # "female", "male", "other"
    community: Optional[str] = None               # "SC", "ST", "SCC", "MBC", "BC", "OC"
    annual_income: Optional[float] = None         # In INR
    studied_govt_school: Optional[bool] = None    # 6th to 12th in TN Govt School
    is_first_graduate: Optional[bool] = None      # First graduate in family
    has_disability: Optional[bool] = None         # Certified disability
    course_type: Optional[str] = None             # "engineering", "arts_science", "medical", "diploma"
    institution_type: Optional[str] = None        # "government", "private", "aided"
    marks_percentage: Optional[float] = None      # 12th / Diploma percentage
    tuition_fee: Optional[float] = None           # Annual tuition fee in INR
    is_hosteller: Optional[bool] = None           # Hosteller or day scholar
    currently_on_scholarship: Optional[bool] = None  # Already receiving any scholarship

    def to_dict(self) -> dict:
        """Convert profile to dictionary."""
        return {
            "gender": self.gender,
            "community": self.community,
            "annual_income": self.annual_income,
            "studied_govt_school": self.studied_govt_school,
            "is_first_graduate": self.is_first_graduate,
            "has_disability": self.has_disability,
            "course_type": self.course_type,
            "institution_type": self.institution_type,
            "marks_percentage": self.marks_percentage,
            "tuition_fee": self.tuition_fee,
            "is_hosteller": self.is_hosteller,
            "currently_on_scholarship": self.currently_on_scholarship,
        }

    def completion_percentage(self) -> float:
        """Calculate how much of the profile is complete (0.0 to 1.0)."""
        fields = [
            self.gender,
            self.community,
            self.annual_income,
            self.studied_govt_school,
            self.is_first_graduate,
            self.has_disability,
            self.marks_percentage,
        ]
        filled = sum(1 for f in fields if f is not None)
        return filled / len(fields) if fields else 0.0
