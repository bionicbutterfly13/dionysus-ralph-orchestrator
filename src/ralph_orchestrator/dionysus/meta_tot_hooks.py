"""Meta-ToT (Tree of Thought) Hooks for Ralph Orchestrator.

Integrates Ralph iteration cycles with Meta-ToT decision analysis,
enabling active inference-based reasoning and decision provenance tracking.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
from enum import Enum


class DecisionType(str, Enum):
    """Types of decisions made during orchestration."""

    APPROACH_SELECTION = "approach_selection"  # Choosing implementation approach
    TOOL_SELECTION = "tool_selection"          # Selecting tools to use
    ITERATION_STRATEGY = "iteration_strategy"  # Planning iteration strategy
    COMPLETION_CRITERIA = "completion_criteria" # Determining when done
    ERROR_RECOVERY = "error_recovery"          # Handling errors


class MetaToTHooks:
    """Meta-ToT decision tracking hooks for Ralph orchestrator.

    Captures decision points during orchestration and analyzes them using
    active inference principles (surprise, confidence, free energy).
    """

    def __init__(self, enabled: bool = True):
        """Initialize Meta-ToT hooks.

        Args:
            enabled: Whether Meta-ToT tracking is enabled
        """
        self.enabled = enabled
        self._decisions: List[Dict[str, Any]] = []
        self._current_decision_context: Optional[Dict[str, Any]] = None

    def begin_decision(
        self,
        decision_type: DecisionType,
        context: str,
        alternatives: List[str]
    ) -> None:
        """Begin tracking a decision point.

        Args:
            decision_type: Type of decision being made
            context: Context/reason for the decision
            alternatives: Available alternatives being considered
        """
        if not self.enabled:
            return

        self._current_decision_context = {
            "decision_type": decision_type.value,
            "context": context,
            "alternatives": alternatives,
            "start_time": datetime.now().isoformat()
        }

    def record_decision(
        self,
        selected_alternative: str,
        reasoning: str,
        confidence: float = 0.5,
        expected_surprise: float = 0.5,
        free_energy: float = 1.0
    ) -> None:
        """Record a completed decision with active inference metrics.

        Args:
            selected_alternative: The chosen alternative
            reasoning: Explanation of why this was chosen
            confidence: Confidence in decision (0-1)
            expected_surprise: Expected surprise/uncertainty (0-1)
            free_energy: Free energy estimate (higher = more uncertain)
        """
        if not self.enabled or not self._current_decision_context:
            return

        decision = {
            **self._current_decision_context,
            "selected_alternative": selected_alternative,
            "reasoning": reasoning,
            "confidence": confidence,
            "expected_surprise": expected_surprise,
            "free_energy": free_energy,
            "completion_time": datetime.now().isoformat()
        }

        self._decisions.append(decision)
        self._current_decision_context = None

    def record_quick_decision(
        self,
        decision_type: DecisionType,
        context: str,
        selected_alternative: str,
        reasoning: str,
        confidence: float = 0.5
    ) -> None:
        """Record a decision without begin/complete flow (convenience method).

        Args:
            decision_type: Type of decision
            context: Decision context
            selected_alternative: Chosen alternative
            reasoning: Why this was chosen
            confidence: Decision confidence (0-1)
        """
        if not self.enabled:
            return

        decision = {
            "decision_type": decision_type.value,
            "context": context,
            "alternatives": ["N/A"],
            "selected_alternative": selected_alternative,
            "reasoning": reasoning,
            "confidence": confidence,
            "expected_surprise": 0.3,  # Default: low surprise for quick decisions
            "free_energy": 0.5,         # Default: moderate uncertainty
            "timestamp": datetime.now().isoformat()
        }

        self._decisions.append(decision)

    def get_decision_history(self) -> List[Dict[str, Any]]:
        """Get full decision history.

        Returns:
            List of decision records
        """
        return self._decisions.copy()

    def get_statistics(self) -> Dict[str, Any]:
        """Get decision statistics.

        Returns:
            Statistics dictionary
        """
        if not self._decisions:
            return {
                "enabled": self.enabled,
                "total_decisions": 0,
                "avg_confidence": 0.0,
                "avg_free_energy": 0.0,
                "decision_types": {}
            }

        # Calculate averages
        total_confidence = sum(d.get("confidence", 0.5) for d in self._decisions)
        total_free_energy = sum(d.get("free_energy", 1.0) for d in self._decisions)
        avg_confidence = total_confidence / len(self._decisions)
        avg_free_energy = total_free_energy / len(self._decisions)

        # Count by type
        decision_type_counts = {}
        for decision in self._decisions:
            dtype = decision.get("decision_type", "unknown")
            decision_type_counts[dtype] = decision_type_counts.get(dtype, 0) + 1

        return {
            "enabled": self.enabled,
            "total_decisions": len(self._decisions),
            "avg_confidence": round(avg_confidence, 3),
            "avg_free_energy": round(avg_free_energy, 3),
            "decision_types": decision_type_counts
        }

    def export_decision_tree(self) -> Dict[str, Any]:
        """Export decision tree for visualization/analysis.

        Returns:
            Decision tree structure
        """
        return {
            "total_decisions": len(self._decisions),
            "decisions": self._decisions,
            "statistics": self.get_statistics(),
            "export_time": datetime.now().isoformat()
        }
