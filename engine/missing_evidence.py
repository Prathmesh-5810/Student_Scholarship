"""
Missing evidence detector and opportunity ledger builder.
Identifies what documents could unlock additional funding.
"""

from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class OpportunityLedgerItem:
    scheme_name: str
    potential_value: float
    missing_document: str
    how_to_obtain: str


class MissingEvidenceDetector:
    def __init__(self):
        """Initialize the missing evidence detector."""
        pass

    def identify_missing_evidence(
        self,
        student_profile: Dict,
        all_schemes: List[Dict],
    ) -> Tuple[List[Dict], List[Dict]]:
        """
        Separate schemes into ELIGIBLE, INELIGIBLE, and MISSING_EVIDENCE.

        Returns:
            (eligible_schemes, ineligible_schemes, pending_schemes)
        """
        eligible = []
        ineligible = []
        pending = []

        for scheme in all_schemes:
            status, reason = self._evaluate_single_scheme(student_profile, scheme)

            scheme_copy = scheme.copy()
            scheme_copy["evaluation_reason"] = reason

            if status == "ELIGIBLE":
                eligible.append(scheme_copy)
            elif status == "INELIGIBLE":
                ineligible.append(scheme_copy)
            else:  # MISSING_EVIDENCE
                pending.append(scheme_copy)

        return eligible, ineligible, pending

    def _evaluate_single_scheme(
        self,
        student_profile: Dict,
        scheme: Dict,
    ) -> Tuple[str, str]:
        """
        Evaluate a single scheme against student profile.

        Returns:
            (status, reason) where status in {"ELIGIBLE", "INELIGIBLE", "MISSING_EVIDENCE"}
        """

        # Extract student attributes
        community = student_profile.get("community")
        annual_income = student_profile.get("annual_income")
        gender = student_profile.get("gender")
        studied_govt_school = student_profile.get("studied_govt_school")
        is_first_graduate = student_profile.get("is_first_graduate")
        has_disability = student_profile.get("has_disability")
        marks_percentage = student_profile.get("marks_percentage")

        # Extract scheme requirements
        scheme_max_income = scheme.get("max_income", float("inf"))
        scheme_min_marks = scheme.get("min_marks", 0.0)
        scheme_communities = scheme.get("allowed_communities", set())
        if isinstance(scheme_communities, str):
            scheme_communities = set(scheme_communities.split(","))
        scheme_req_govt_school = scheme.get("req_govt_school", False)
        scheme_req_female = scheme.get("req_female", False)
        scheme_req_first_graduate = scheme.get("req_first_graduate", False)
        scheme_req_disability = scheme.get("req_disability", False)

        # Check income
        if annual_income is not None:
            if annual_income > scheme_max_income:
                return "INELIGIBLE", f"Income (₹{annual_income:,.0f}) exceeds ₹{scheme_max_income:,.0f} limit."
        elif scheme_max_income != float("inf"):
            return "MISSING_EVIDENCE", "Annual income information needed."

        # Check community
        if scheme_communities:
            if community is None:
                return "MISSING_EVIDENCE", "Community/Caste information needed."
            if community not in scheme_communities:
                return "INELIGIBLE", f"Not eligible. Scheme for: {', '.join(scheme_communities)}."

        # Check gender
        if scheme_req_female:
            if gender is None:
                return "MISSING_EVIDENCE", "Gender information needed."
            if gender.lower() != "female":
                return "INELIGIBLE", "Scheme restricted to female students."

        # Check government school
        if scheme_req_govt_school:
            if studied_govt_school is None:
                return "MISSING_EVIDENCE", "Government school background needed."
            if not studied_govt_school:
                return "INELIGIBLE", "Requires TN Government school (6th-12th)."

        # Check first-generation
        if scheme_req_first_graduate:
            if is_first_graduate is None:
                return "MISSING_EVIDENCE", "First-generation status needed. Document: Parent affidavit."
            if not is_first_graduate:
                return "INELIGIBLE", "Requires first-generation graduate status."

        # Check disability
        if scheme_req_disability:
            if has_disability is None:
                return "MISSING_EVIDENCE", "Disability status needed. Document: UDID certificate."
            if not has_disability:
                return "INELIGIBLE", "Scheme restricted to certified disabled students."

        # Check marks
        if marks_percentage is not None:
            if marks_percentage < scheme_min_marks:
                return "INELIGIBLE", f"Marks ({marks_percentage}%) below minimum ({scheme_min_marks}%)."

        return "ELIGIBLE", "All requirements satisfied."

    def build_opportunity_ledger(
        self,
        pending_schemes: List[Dict],
        ineligible_schemes: List[Dict],
    ) -> List[Dict]:
        """
        Build an opportunity ledger showing what missing documents could unlock funding.

        Returns:
            List of opportunity items with potential value and how to obtain.
        """
        opportunities = []

        # Pending schemes are high-potential (only missing documents)
        for scheme in pending_schemes:
            reason = scheme.get("evaluation_reason", "")
            scheme_copy = {
                "scheme_name": scheme.get("name"),
                "potential_value": scheme.get("benefit_value", 0),
                "status": "PENDING",
                "missing_reason": reason,
                "document_type": self._extract_document_type(reason),
                "how_to_obtain": self._get_obtention_advice(reason),
            }
            opportunities.append(scheme_copy)

        return opportunities

    def _extract_document_type(self, reason: str) -> str:
        """Extract document type from evaluation reason."""
        if "Parent affidavit" in reason or "first-generation" in reason.lower():
            return "First-Generation Graduate Certificate / Parent Affidavit"
        elif "UDID" in reason or "Disability" in reason:
            return "UDID Certificate / Disability Certificate"
        elif "income" in reason.lower():
            return "Income Certificate"
        elif "Government school" in reason or "school background" in reason.lower():
            return "School Transfer Certificate"
        elif "Gender" in reason or "gender" in reason.lower():
            return "Birth Certificate / Aadhaar"
        elif "Community" in reason or "Caste" in reason:
            return "Community Certificate"
        return "Supporting Document"

    def _get_obtention_advice(self, reason: str) -> str:
        """Get advice on how to obtain the missing document."""
        if "Parent affidavit" in reason or "first-generation" in reason.lower():
            return "Get notarized affidavit from parents stating you are first graduate. Available at: Revenue Office or Notary."
        elif "UDID" in reason or "Disability" in reason:
            return "Apply online at www.divyangjan.gov.in or visit District Disability Authority."
        elif "income" in reason.lower():
            return "Get from: Income Tax Return (ITR), or Income Certificate from Revenue Tahsildar."
        elif "Government school" in reason or "school background" in reason.lower():
            return "Request from: Your school's principal or District Education Office."
        elif "Gender" in reason or "gender" in reason.lower():
            return "Use: Aadhaar Card, Birth Certificate, or Passport."
        elif "Community" in reason or "Caste" in reason:
            return "Get from: Revenue Office (Tahsildar) or District Welfare Office."
        return "Contact the concerned department for guidance."

    def summarize_missing_evidence(self, pending_schemes: List[Dict]) -> str:
        """
        Generate a human-readable summary of missing evidence.
        """
        if not pending_schemes:
            return ""

        unique_reasons = set()
        for scheme in pending_schemes:
            reason = scheme.get("evaluation_reason", "")
            if reason:
                unique_reasons.add(reason)

        if not unique_reasons:
            return ""

        summary = "📋 Missing Information:\n"
        for i, reason in enumerate(unique_reasons, 1):
            summary += f"{i}. {reason}\n"

        return summary.strip()


def get_default_detector() -> MissingEvidenceDetector:
    """Return a default missing evidence detector."""
    return MissingEvidenceDetector()
