"""HeartbeatAgent OODA Loop Integration for Ralph Orchestrator.

Connects Ralph iteration cycles to Dionysus HeartbeatAgent's OODA
(Observe-Orient-Decide-Act) decision loop for consciousness-aware orchestration.
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
from enum import Enum


class OODAPhase(str, Enum):
    """OODA loop phases in HeartbeatAgent."""

    OBSERVE = "observe"    # Perception: gather context
    ORIENT = "orient"      # Reasoning: analyze and understand
    DECIDE = "decide"      # Metacognition: plan action
    ACT = "act"           # Execution: perform action


class HeartbeatIntegration:
    """Integration between Ralph orchestration and HeartbeatAgent OODA loop.

    Maps Ralph iteration cycles to OODA phases:
    - Observe: Read prompt, check git status, recall context
    - Orient: Analyze task, decompose requirements
    - Decide: Plan iteration strategy, select tools
    - Act: Execute agent, process results
    """

    def __init__(
        self,
        enabled: bool = True,
        planning_interval: int = 3
    ):
        """Initialize HeartbeatAgent integration.

        Args:
            enabled: Whether integration is enabled
            planning_interval: OODA cycles between replanning (default: 3)
        """
        self.enabled = enabled
        self.planning_interval = planning_interval

        self._current_phase = OODAPhase.OBSERVE
        self._cycle_count = 0
        self._phase_history: List[Dict] = []
        self._last_replan_cycle = 0

    def begin_iteration(self, iteration_num: int) -> OODAPhase:
        """Begin a new iteration cycle, starting with OBSERVE phase.

        Args:
            iteration_num: Current iteration number

        Returns:
            Initial OODA phase (OBSERVE)
        """
        if not self.enabled:
            return OODAPhase.ACT  # Skip to execution if disabled

        self._cycle_count += 1
        self._current_phase = OODAPhase.OBSERVE

        self._record_phase_transition(
            OODAPhase.OBSERVE,
            iteration_num,
            reason="iteration_start"
        )

        return self._current_phase

    def transition_to_orient(
        self,
        iteration_num: int,
        observations: Dict[str, Any]
    ) -> OODAPhase:
        """Transition from OBSERVE to ORIENT phase.

        Args:
            iteration_num: Current iteration number
            observations: Data gathered during OBSERVE phase

        Returns:
            ORIENT phase
        """
        if not self.enabled:
            return OODAPhase.ACT

        self._current_phase = OODAPhase.ORIENT

        self._record_phase_transition(
            OODAPhase.ORIENT,
            iteration_num,
            reason="analysis_required",
            metadata={"observation_keys": list(observations.keys())}
        )

        return self._current_phase

    def transition_to_decide(
        self,
        iteration_num: int,
        analysis_results: Dict[str, Any]
    ) -> OODAPhase:
        """Transition from ORIENT to DECIDE phase.

        Args:
            iteration_num: Current iteration number
            analysis_results: Results from ORIENT analysis

        Returns:
            DECIDE phase
        """
        if not self.enabled:
            return OODAPhase.ACT

        self._current_phase = OODAPhase.DECIDE

        # Check if replanning is needed
        should_replan = (
            self._cycle_count - self._last_replan_cycle >= self.planning_interval
        )

        self._record_phase_transition(
            OODAPhase.DECIDE,
            iteration_num,
            reason="planning_required",
            metadata={
                "should_replan": should_replan,
                "cycles_since_replan": self._cycle_count - self._last_replan_cycle
            }
        )

        if should_replan:
            self._last_replan_cycle = self._cycle_count

        return self._current_phase

    def transition_to_act(
        self,
        iteration_num: int,
        action_plan: Dict[str, Any]
    ) -> OODAPhase:
        """Transition from DECIDE to ACT phase.

        Args:
            iteration_num: Current iteration number
            action_plan: Planned actions from DECIDE phase

        Returns:
            ACT phase
        """
        if not self.enabled:
            return OODAPhase.ACT

        self._current_phase = OODAPhase.ACT

        self._record_phase_transition(
            OODAPhase.ACT,
            iteration_num,
            reason="execution_ready",
            metadata={"action_plan_keys": list(action_plan.keys())}
        )

        return self._current_phase

    def complete_iteration(self, iteration_num: int, success: bool) -> None:
        """Complete an iteration cycle.

        Args:
            iteration_num: Current iteration number
            success: Whether iteration succeeded
        """
        if not self.enabled:
            return

        self._record_phase_transition(
            None,
            iteration_num,
            reason="iteration_complete",
            metadata={"success": success}
        )

    def _record_phase_transition(
        self,
        phase: Optional[OODAPhase],
        iteration_num: int,
        reason: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """Record a phase transition in history.

        Args:
            phase: New phase (or None for completion)
            iteration_num: Current iteration number
            reason: Reason for transition
            metadata: Additional metadata
        """
        self._phase_history.append({
            "timestamp": datetime.now().isoformat(),
            "phase": phase.value if phase else "complete",
            "iteration": iteration_num,
            "cycle": self._cycle_count,
            "reason": reason,
            "metadata": metadata or {}
        })

    def get_current_phase(self) -> OODAPhase:
        """Get current OODA phase.

        Returns:
            Current phase
        """
        return self._current_phase

    def get_statistics(self) -> Dict[str, Any]:
        """Get OODA loop statistics.

        Returns:
            Statistics dictionary
        """
        phase_counts = {}
        for record in self._phase_history:
            phase = record["phase"]
            phase_counts[phase] = phase_counts.get(phase, 0) + 1

        return {
            "enabled": self.enabled,
            "current_phase": self._current_phase.value,
            "total_cycles": self._cycle_count,
            "planning_interval": self.planning_interval,
            "phase_transitions": len(self._phase_history),
            "phase_counts": phase_counts
        }

    def get_phase_history(self) -> List[Dict]:
        """Get full phase transition history.

        Returns:
            List of phase transition records
        """
        return self._phase_history.copy()
