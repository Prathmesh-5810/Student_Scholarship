"""
ML HOOK: Supervised Learning Layer
Predicts P(Disbursed | student_profile, scheme)
Activates automatically when student CSV has enough rows.

Input: StudentProfile, Scheme → Output: float (0.0 to 1.0)
"""

import logging

logger = logging.getLogger(__name__)


def predict_disbursal_probability(student_features: dict, scheme_id: str) -> float:
    """
    ML HOOK: Predicts the probability that a student's scholarship will be
    successfully disbursed for a given scheme.

    Currently returns 1.0 (assume full disbursement).

    When the student CSV dataset reaches sufficient size (100+ rows),
    replace this with a trained RandomForest or XGBoost classifier:

    Model Input:
        - annual_income
        - marks_percentage
        - community
        - gender
        - institution_type
        - course_type

    Model Output:
        - P(Disbursed=1 | features)

    This multiplies the nominal benefit value to get expected realizable benefit:
        Expected_Benefit = Nominal_Benefit × P(Disbursed)

    Args:
        student_features: Dictionary with keys like annual_income, marks_percentage, etc.
        scheme_id: The scheme identifier

    Returns:
        float between 0.0 and 1.0 representing disbursal probability
    """
    # ML HOOK: Replace with trained model when dataset is ready
    logger.debug(f"[ML HOOK] Supervised: Using default disbursal probability (1.0) for {scheme_id}")
    return 1.0


def get_disbursal_confidence_explanation(probability: float) -> str:
    """Return a human-readable explanation of disbursal confidence."""
    if probability >= 0.95:
        return "Very High (95%+) - Fast disbursement expected"
    elif probability >= 0.75:
        return "High (75-95%) - Likely to disburse"
    elif probability >= 0.50:
        return "Moderate (50-75%) - Check eligibility carefully"
    else:
        return "Low (<50%) - Higher rejection risk"
