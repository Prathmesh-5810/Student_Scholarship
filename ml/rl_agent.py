"""
ML HOOK: Reinforcement Learning Intake Policy Agent
Decides which question to ask next to maximize expected payout with minimum user friction.

State: known attributes + missing flags + current bundle value
Action: ask specific document/field OR terminate and run optimizer
Reward: delta in expected payout minus interaction cost
"""

import logging

logger = logging.getLogger(__name__)


def get_next_action(state: dict) -> str:
    """
    ML HOOK: Determines the optimal next action in the intake interview.

    Currently returns "CONTINUE_INTAKE" (let FRIYEN handle naturally).

    When the student CSV dataset reaches sufficient size (1000+ records),
    replace this with a trained Q-Learning agent or Policy Gradient model:

    State Space (s_t):
        - x_known: attributes already provided (gender, community, income, etc.)
        - m_missing: missing attributes that could unlock funds
        - V_current: current potential payout (₹)
        - cluster_id: student demographic archetype

    Action Space (a):
        - "ASK_COMMUNITY": Ask for caste/community
        - "ASK_INCOME": Ask for annual family income
        - "ASK_GOVT_SCHOOL": Ask for government school background
        - "ASK_FIRST_GEN": Ask for first-generation status
        - "ASK_DISABILITY": Ask for disability certificate status
        - "ASK_MARKS": Ask for marks percentage
        - "TERMINATE": Stop intake and run optimizer

    Reward Function:
        R(s_t, a, s_t+1) = {
            (V_new - V_old) - 10: if action unlocks new schemes
            -10: for each question asked (user fatigue penalty)
            +50: upon TERMINATE (decision achieved)
        }

    The agent learns to:
    1. Ask high-leverage questions first (those unlocking most ₹)
    2. Skip questions that don't change the outcome
    3. Stop before user fatigue sets in (typically after 4-5 turns)

    Example Optimal Policies by Cluster:
        Rural First-Gen: Ask Income → Ask Community → Ask Govt School → TERMINATE
        Urban Merit: Ask Marks → Ask Disability → TERMINATE
        Economically Vulnerable: Ask Income → TERMINATE (minimize friction)

    Args:
        state: Dictionary containing:
            - known_fields: List of field names already provided
            - missing_fields: List of field names still needed
            - current_potential_value: ₹ amount based on known data
            - cluster_id: Student demographic cluster

    Returns:
        str: Action name (e.g., "ASK_INCOME", "TERMINATE")
    """
    # ML HOOK: Replace with trained Q-Learning agent when dataset is ready
    logger.debug(f"[ML HOOK] RL Agent: Using default policy (CONTINUE_INTAKE)")
    return "CONTINUE_INTAKE"


def explain_action_choice(action: str, reason: str) -> str:
    """Return a human-readable explanation of why an action was chosen."""
    explanations = {
        "ASK_COMMUNITY": "Community info can unlock community-specific scholarships.",
        "ASK_INCOME": "Income determines eligibility for most schemes.",
        "ASK_GOVT_SCHOOL": "Government school background unlocks Pudhumai Penn & Tamil Pudhalvan.",
        "ASK_FIRST_GEN": "First-generation status unlocks tuition concession.",
        "ASK_DISABILITY": "Disability status opens access to reserved scholarships.",
        "ASK_MARKS": "Marks percentage determines merit-based scheme eligibility.",
        "TERMINATE": "Sufficient information gathered. Running optimizer now.",
    }
    return explanations.get(action, reason or "Proceeding to next step.")


def get_rl_status() -> dict:
    """Return status of RL layer."""
    return {
        "rl_active": False,
        "model_trained": False,
        "min_dataset_size": 1000,
        "current_policy": "default_friyen_logic",
        "message": "RL intake policy agent is dormant. Will activate when student CSV reaches 1000+ rows."
    }
