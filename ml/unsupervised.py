"""
ML HOOK: Unsupervised Learning Layer
Clusters students into demographic archetypes.
Activates when student CSV has minimum 100 rows.

Input: StudentProfile features → Output: int (cluster ID)
"""

import logging

logger = logging.getLogger(__name__)


def get_student_cluster(student_features: dict) -> int:
    """
    ML HOOK: Clusters a student into a demographic archetype.

    Currently returns 0 (default cluster).

    When the student CSV dataset reaches sufficient size (100+ rows),
    replace this with a trained KMeans or Gaussian Mixture Model:

    Clustering Features:
        - annual_income
        - marks_percentage
        - studied_govt_school
        - is_first_graduate
        - community

    Example Archetypes (k=3):
        Cluster 0: "Rural First-Gen Day Scholar"
            - Lower income, government school, high motivation
        Cluster 1: "Urban Merit Hosteller"
            - Mixed income, private institution, competitive marks
        Cluster 2: "Economically Vulnerable"
            - Very low income, may need urgent support

    This clustering helps:
    1. Discover hidden patterns in rejections
    2. Identify which schemes work best for each segment
    3. Personalize the intake interview strategy (RL layer uses this)

    Args:
        student_features: Dictionary with income, marks, community, etc.

    Returns:
        int representing the cluster ID (0, 1, 2, etc.)
    """
    # ML HOOK: Replace with trained KMeans/GMM when dataset is ready
    logger.debug(f"[ML HOOK] Unsupervised: Using default cluster (0)")
    return 0


def get_cluster_description(cluster_id: int) -> str:
    """Return a human-readable description of the cluster."""
    descriptions = {
        0: "Default Cluster (Unclassified)",
        1: "Rural First-Generation Scholar",
        2: "Urban Merit Student",
        3: "Economically Vulnerable",
    }
    return descriptions.get(cluster_id, "Unknown Cluster")
