"""
Conflict graph and resolution logic.
Models scheme incompatibilities and finds valid combinations.
"""

from typing import List, Dict, Set, Tuple
from dataclasses import dataclass

@dataclass
class ConflictEdge:
    scheme_a: str
    scheme_b: str
    reason: str

# Hardcoded conflict matrix
HARDCODED_CONFLICTS = [
    ConflictEdge(
        scheme_a="aicte_pragati",
        scheme_b="pudhumai_penn",
        reason="AICTE Pragati prohibits simultaneous claiming of state maintenance stipends."
    ),
    ConflictEdge(
        scheme_a="aicte_pragati",
        scheme_b="tamil_pudhalvan",
        reason="AICTE Pragati prohibits simultaneous claiming of state maintenance stipends."
    ),
    ConflictEdge(
        scheme_a="post_matric_sc_st",
        scheme_b="first_gen_tuition",
        reason="Cannot claim two 100% tuition waivers simultaneously under G.O. guidelines."
    ),
    ConflictEdge(
        scheme_a="post_matric_sc_st",
        scheme_b="bc_mbc_free_edu",
        reason="Cannot claim two tuition waivers simultaneously. Only one tuition waiver allowed per student."
    ),
    ConflictEdge(
        scheme_a="first_gen_tuition",
        scheme_b="bc_mbc_free_edu",
        reason="Cannot claim two tuition waivers simultaneously. Only one tuition waiver allowed per student."
    ),
]

class ConflictGraph:
    def __init__(self, conflicts: List[ConflictEdge] = None):
        """Initialize the conflict graph with hardcoded conflicts."""
        self.conflicts = conflicts or HARDCODED_CONFLICTS
        self.adjacency = self._build_adjacency_matrix()

    def _build_adjacency_matrix(self) -> Dict[str, Set[str]]:
        """Build bidirectional adjacency matrix from conflict edges."""
        adj = {}
        for edge in self.conflicts:
            if edge.scheme_a not in adj:
                adj[edge.scheme_a] = set()
            if edge.scheme_b not in adj:
                adj[edge.scheme_b] = set()
            adj[edge.scheme_a].add(edge.scheme_b)
            adj[edge.scheme_b].add(edge.scheme_a)
        return adj

    def are_conflicting(self, scheme_a: str, scheme_b: str) -> bool:
        """Check if two schemes conflict."""
        if scheme_a not in self.adjacency:
            return False
        return scheme_b in self.adjacency[scheme_a]

    def get_conflict_reason(self, scheme_a: str, scheme_b: str) -> str:
        """Get the reason why two schemes conflict."""
        for edge in self.conflicts:
            if (edge.scheme_a == scheme_a and edge.scheme_b == scheme_b) or \
               (edge.scheme_a == scheme_b and edge.scheme_b == scheme_a):
                return edge.reason
        return "Schemes are incompatible."

    def find_conflicts_in_list(self, scheme_ids: List[str]) -> List[Tuple[str, str, str]]:
        """
        Find all conflicts within a list of schemes.
        Returns: List of (scheme_a, scheme_b, reason) tuples
        """
        conflicts = []
        for i, scheme_a in enumerate(scheme_ids):
            for scheme_b in scheme_ids[i + 1 :]:
                if self.are_conflicting(scheme_a, scheme_b):
                    reason = self.get_conflict_reason(scheme_a, scheme_b)
                    conflicts.append((scheme_a, scheme_b, reason))
        return conflicts

    def resolve_tuition_waivers(
        self,
        qualified_schemes: List[Dict],
    ) -> Tuple[List[Dict], List[Dict]]:
        """
        Resolve tuition waiver conflicts.
        Only one tuition waiver allowed. Select highest value.

        Returns:
            (selected_schemes, dropped_schemes)
        """
        waivers = [s for s in qualified_schemes if s.get("benefit_type") == "TUITION_WAIVER"]
        stipends = [s for s in qualified_schemes if s.get("benefit_type") == "STIPEND"]

        if len(waivers) <= 1:
            return qualified_schemes, []

        # Sort waivers by benefit value (descending)
        waivers_sorted = sorted(waivers, key=lambda x: x.get("benefit_value", 0), reverse=True)
        selected_waiver = waivers_sorted[0]
        dropped_waivers = waivers_sorted[1:]

        # Keep the highest-value waiver, drop the rest
        result = [selected_waiver] + stipends
        return result, dropped_waivers

    def resolve_maintenance_stipend_conflicts(
        self,
        qualified_schemes: List[Dict],
    ) -> Tuple[List[Dict], List[Dict]]:
        """
        Resolve Central vs. State maintenance stipend conflicts.
        AICTE Pragati (Central, ₹50k) > Pudhumai Penn (State, ₹12k) > Tamil Pudhalvan (State, ₹12k)

        Returns:
            (selected_schemes, dropped_schemes)
        """
        stipends = [s for s in qualified_schemes if s.get("benefit_type") == "STIPEND"]
        waivers = [s for s in qualified_schemes if s.get("benefit_type") == "TUITION_WAIVER"]

        aicte_pragati = [s for s in stipends if s.get("scheme_id") == "aicte_pragati"]
        state_stipends = [s for s in stipends if s.get("scheme_id") in ["pudhumai_penn", "tamil_pudhalvan"]]

        dropped = []

        # If AICTE Pragati is present, drop state stipends
        if aicte_pragati:
            dropped.extend(state_stipends)
            result = [aicte_pragati[0]] + waivers
        else:
            result = stipends + waivers

        return result, dropped

    def resolve_all_conflicts(
        self,
        qualified_schemes: List[Dict],
    ) -> Tuple[List[Dict], List[Dict]]:
        """
        Resolve all conflicts in the qualified schemes list.
        Applies conflict resolution rules in order:
        1. Tuition waivers (keep highest)
        2. Maintenance stipends (AICTE > State)

        Returns:
            (final_bundle, dropped_schemes_with_reasons)

        Ensures no duplicate schemes in dropped list.
        """
        working_bundle = qualified_schemes.copy()
        all_dropped = []
        dropped_scheme_ids = set()  # Track scheme IDs to avoid duplicates

        # Step 1: Resolve tuition waivers
        working_bundle, dropped_waivers = self.resolve_tuition_waivers(working_bundle)
        for scheme in dropped_waivers:
            scheme_id = scheme.get("scheme_id")
            if scheme_id and scheme_id not in dropped_scheme_ids:
                all_dropped.append(scheme)
                dropped_scheme_ids.add(scheme_id)

        # Step 2: Resolve maintenance stipends
        working_bundle, dropped_stipends = self.resolve_maintenance_stipend_conflicts(working_bundle)
        for scheme in dropped_stipends:
            scheme_id = scheme.get("scheme_id")
            if scheme_id and scheme_id not in dropped_scheme_ids:
                all_dropped.append(scheme)
                dropped_scheme_ids.add(scheme_id)

        return working_bundle, all_dropped


def get_default_conflict_graph() -> ConflictGraph:
    """Return the default conflict graph with hardcoded conflicts."""
    return ConflictGraph(HARDCODED_CONFLICTS)
