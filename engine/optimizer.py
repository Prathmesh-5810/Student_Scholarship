"""
MILP knapsack optimizer for finding maximum-value legal scholarship bundles.
Uses scipy.optimize.milp for deterministic optimization.
"""

from typing import List, Dict, Tuple, Optional
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import logging

logger = logging.getLogger(__name__)


class ScholarshipOptimizer:
    def __init__(self):
        """Initialize the MILP optimizer."""
        self.solver_active = True

    def optimize_bundle(
        self,
        qualified_schemes: List[Dict],
        conflict_graph,
    ) -> Dict:
        """
        Find the maximum-value legal combination of schemes.

        Args:
            qualified_schemes: List of eligible schemes with benefit_value, scheme_id, benefit_type
            conflict_graph: ConflictGraph instance with conflict rules

        Returns:
            {
                "optimal_bundle": List[Dict],
                "total_value": float,
                "optimization_method": "ilp" | "conflict_resolution",
                "dropped_schemes": List[Dict]
            }
        """

        if not qualified_schemes:
            return {
                "optimal_bundle": [],
                "total_value": 0.0,
                "optimization_method": "none",
                "dropped_schemes": []
            }

        # Step 1: Resolve known conflicts first
        resolved_bundle, dropped_by_conflict = conflict_graph.resolve_all_conflicts(
            qualified_schemes
        )

        # Step 2: Apply MILP optimization if needed
        if len(resolved_bundle) > 1:
            try:
                final_bundle, dropped_by_milp = self._apply_milp_optimization(
                    resolved_bundle, conflict_graph
                )
            except Exception as e:
                logger.warning(f"MILP optimization failed: {str(e)}. Using conflict resolution result.")
                final_bundle = resolved_bundle
                dropped_by_milp = []
        else:
            final_bundle = resolved_bundle
            dropped_by_milp = []

        total_value = sum(s.get("benefit_value", 0) for s in final_bundle)
        all_dropped = dropped_by_conflict + dropped_by_milp

        return {
            "optimal_bundle": final_bundle,
            "total_value": total_value,
            "optimization_method": "ilp" if dropped_by_milp else "conflict_resolution",
            "dropped_schemes": all_dropped
        }

    def _apply_milp_optimization(
        self,
        schemes: List[Dict],
        conflict_graph,
    ) -> Tuple[List[Dict], List[Dict]]:
        """
        Apply Integer Linear Programming to maximize total benefit.

        Objective: Maximize sum(benefit_i * x_i)
        Constraints:
            - x_i in {0, 1} (binary)
            - x_i + x_j <= 1 for conflicting schemes i, j

        Returns:
            (optimal_schemes, dropped_schemes)
        """

        n = len(schemes)
        if n == 0:
            return [], []

        scheme_ids = [s.get("scheme_id") for s in schemes]
        id_to_idx = {sid: i for i, sid in enumerate(scheme_ids)}

        # Objective: Maximize benefit (negate for minimization)
        c = -np.array([s.get("benefit_value", 0) for s in schemes], dtype=float)

        # Build constraints
        A_rows = []
        lhs = []
        rhs = []

        # Constraint 1: Conflict pairs (x_i + x_j <= 1)
        for i, scheme_a_id in enumerate(scheme_ids):
            for j, scheme_b_id in enumerate(scheme_ids):
                if i < j and conflict_graph.are_conflicting(scheme_a_id, scheme_b_id):
                    row = np.zeros(n)
                    row[i] = 1.0
                    row[j] = 1.0
                    A_rows.append(row)
                    lhs.append(0.0)
                    rhs.append(1.0)

        # Constraint 2: Only one tuition waiver
        tuition_indices = [
            i for i, s in enumerate(schemes)
            if s.get("benefit_type") == "TUITION_WAIVER"
        ]
        if len(tuition_indices) > 1:
            row = np.zeros(n)
            for idx in tuition_indices:
                row[idx] = 1.0
            A_rows.append(row)
            lhs.append(0.0)
            rhs.append(1.0)

        # Build constraint matrix
        if A_rows:
            A = np.array(A_rows)
            constraints = LinearConstraint(A, lhs, rhs)
        else:
            constraints = None

        # Solve MILP
        try:
            res = milp(
                c=c,
                integrality=np.ones(n),
                constraints=constraints,
                bounds=Bounds(lb=np.zeros(n), ub=np.ones(n))
            )

            if not res.success:
                logger.warning(f"MILP solver did not converge: {res.status_message}")
                return schemes, []

            # Extract solution
            selected_flags = np.round(res.x).astype(bool)
            optimal_bundle = [schemes[i] for i, flag in enumerate(selected_flags) if flag]
            dropped = [schemes[i] for i, flag in enumerate(selected_flags) if not flag]

            return optimal_bundle, dropped

        except Exception as e:
            logger.error(f"MILP error: {str(e)}")
            raise

    def calculate_total_benefit(self, bundle: List[Dict]) -> float:
        """Calculate total annual benefit for a bundle."""
        return sum(s.get("benefit_value", 0) for s in bundle)


def get_default_optimizer() -> ScholarshipOptimizer:
    """Return a default optimizer instance."""
    return ScholarshipOptimizer()
