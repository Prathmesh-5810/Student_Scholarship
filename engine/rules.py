"""
Hardcoded Government Order-based eligibility rules.
Falls back to these when CSV dataset is not available.
"""

from dataclasses import dataclass
from typing import Tuple, Optional

@dataclass
class HardcodedScheme:
    scheme_id: str
    name: str
    benefit_type: str  # "TUITION_WAIVER" or "STIPEND"
    benefit_value: float
    max_income: float
    allowed_communities: set
    req_govt_school: bool
    req_female: bool
    req_first_graduate: bool
    req_disability: bool
    min_marks: float
    official_go: str
    source_url: str

# Hardcoded scheme definitions
HARDCODED_SCHEMES = {
    "pudhumai_penn": HardcodedScheme(
        scheme_id="pudhumai_penn",
        name="Pudhumai Penn (Moovalur Ramamirtham)",
        benefit_type="STIPEND",
        benefit_value=12000.0,
        max_income=float('inf'),
        allowed_communities=set(),
        req_govt_school=True,
        req_female=True,
        req_first_graduate=False,
        req_disability=False,
        min_marks=0.0,
        official_go="G.O. (Ms) No. 64, Social Welfare and Women Empowerment Department",
        source_url="https://www.tnscholarships.gov.in"
    ),
    "post_matric_sc_st": HardcodedScheme(
        scheme_id="post_matric_sc_st",
        name="Post-Matric Scholarship (SC/ST/SCC)",
        benefit_type="TUITION_WAIVER",
        benefit_value=60000.0,
        max_income=250000.0,
        allowed_communities={"SC", "ST", "SCC"},
        req_govt_school=False,
        req_female=False,
        req_first_graduate=False,
        req_disability=False,
        min_marks=0.0,
        official_go="G.O. (Ms) No. 111, Adi Dravidar and Tribal Welfare Department",
        source_url="https://adw.tn.gov.in"
    ),
    "bc_mbc_free_edu": HardcodedScheme(
        scheme_id="bc_mbc_free_edu",
        name="BC/MBC/DNC Free Education Scheme",
        benefit_type="TUITION_WAIVER",
        benefit_value=20000.0,
        max_income=200000.0,
        allowed_communities={"BC", "MBC", "DNC"},
        req_govt_school=False,
        req_female=False,
        req_first_graduate=False,
        req_disability=False,
        min_marks=0.0,
        official_go="G.O. (Ms) No. 45, BC MBC and Minorities Welfare Department",
        source_url="https://www.tnscholarships.gov.in"
    ),
    "first_gen_tuition": HardcodedScheme(
        scheme_id="first_gen_tuition",
        name="First Generation Graduate Tuition Concession",
        benefit_type="TUITION_WAIVER",
        benefit_value=25000.0,
        max_income=float('inf'),
        allowed_communities=set(),
        req_govt_school=False,
        req_female=False,
        req_first_graduate=True,
        req_disability=False,
        min_marks=0.0,
        official_go="G.O. (Ms) No. 85, Higher Education Department J2",
        source_url="https://dte.tn.gov.in"
    ),
    "aicte_pragati": HardcodedScheme(
        scheme_id="aicte_pragati",
        name="AICTE Pragati Scholarship for Girls",
        benefit_type="STIPEND",
        benefit_value=50000.0,
        max_income=800000.0,
        allowed_communities=set(),
        req_govt_school=False,
        req_female=True,
        req_first_graduate=False,
        req_disability=False,
        min_marks=60.0,
        official_go="AICTE Notification No. RIFD/Pragati/2020-21",
        source_url="https://scholarships.gov.in"
    ),
    "tamil_pudhalvan": HardcodedScheme(
        scheme_id="tamil_pudhalvan",
        name="Tamil Pudhalvan Scheme",
        benefit_type="STIPEND",
        benefit_value=12000.0,
        max_income=float('inf'),
        allowed_communities=set(),
        req_govt_school=True,
        req_female=False,
        req_first_graduate=False,
        req_disability=False,
        min_marks=0.0,
        official_go="G.O. (Ms) No. 72, School Education Department",
        source_url="https://www.tnscholarships.gov.in"
    ),
}

def evaluate_hardcoded_eligibility(
    scheme: HardcodedScheme,
    community: Optional[str] = None,
    annual_income: Optional[float] = None,
    gender: Optional[str] = None,
    studied_govt_school: Optional[bool] = None,
    is_first_graduate: Optional[bool] = None,
    has_disability: Optional[bool] = None,
    marks_percentage: Optional[float] = None,
) -> Tuple[str, str]:
    """
    Evaluate eligibility for a single hardcoded scheme.

    Returns:
        (status, reason) where status in {"ELIGIBLE", "INELIGIBLE", "MISSING_EVIDENCE"}
    """

    # Check income ceiling
    if annual_income is not None and annual_income > scheme.max_income:
        return "INELIGIBLE", f"Annual income (₹{annual_income:,.0f}) exceeds scheme limit of ₹{scheme.max_income:,.0f}."

    # Check community if scheme specifies allowed communities
    if scheme.allowed_communities:
        if community is None:
            return "MISSING_EVIDENCE", "Community/Caste information required."
        if community not in scheme.allowed_communities:
            return "INELIGIBLE", f"Scheme restricted to {', '.join(scheme.allowed_communities)}. Your community: {community}."

    # Check gender requirement
    if scheme.req_female:
        if gender is None:
            return "MISSING_EVIDENCE", "Gender information required."
        if gender.lower() != "female":
            return "INELIGIBLE", "Scheme restricted to female students only."

    # Check government school requirement
    if scheme.req_govt_school:
        if studied_govt_school is None:
            return "MISSING_EVIDENCE", "Government school background information required."
        if not studied_govt_school:
            return "INELIGIBLE", "Requires 6th-12th education in Tamil Nadu Government schools."

    # Check first-generation requirement
    if scheme.req_first_graduate:
        if is_first_graduate is None:
            return "MISSING_EVIDENCE", "First-generation graduate status not confirmed. Required document: Parent affidavit."
        if not is_first_graduate:
            return "INELIGIBLE", "Requires first-generation graduate certification."

    # Check disability requirement
    if scheme.req_disability:
        if has_disability is None:
            return "MISSING_EVIDENCE", "Disability status not confirmed. Required document: UDID certificate."
        if not has_disability:
            return "INELIGIBLE", "Scheme restricted to students with certified disability."

    # Check marks requirement
    if marks_percentage is not None and marks_percentage < scheme.min_marks:
        return "INELIGIBLE", f"Marks ({marks_percentage}%) below minimum requirement ({scheme.min_marks}%)."

    # All checks passed
    return "ELIGIBLE", "All eligibility criteria satisfied."


def get_all_hardcoded_schemes() -> dict:
    """Return all hardcoded schemes."""
    return HARDCODED_SCHEMES.copy()
