"""
Engine module initialization.
Exports all engine components.
"""

from .rules import (
    HardcodedScheme,
    HARDCODED_SCHEMES,
    evaluate_hardcoded_eligibility,
    get_all_hardcoded_schemes,
)

from .conflict import (
    ConflictEdge,
    ConflictGraph,
    HARDCODED_CONFLICTS,
    get_default_conflict_graph,
)

from .optimizer import (
    ScholarshipOptimizer,
    get_default_optimizer,
)

from .missing_evidence import (
    OpportunityLedgerItem,
    MissingEvidenceDetector,
    get_default_detector,
)

__all__ = [
    "HardcodedScheme",
    "HARDCODED_SCHEMES",
    "evaluate_hardcoded_eligibility",
    "get_all_hardcoded_schemes",
    "ConflictEdge",
    "ConflictGraph",
    "HARDCODED_CONFLICTS",
    "get_default_conflict_graph",
    "ScholarshipOptimizer",
    "get_default_optimizer",
    "OpportunityLedgerItem",
    "MissingEvidenceDetector",
    "get_default_detector",
]
