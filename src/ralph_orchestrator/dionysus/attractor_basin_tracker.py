"""Attractor Basin Tracker for Ralph Orchestrator.

Tracks cognitive attractor basin transitions during orchestration,
enabling consciousness-aware task decomposition and reasoning patterns.
"""

from typing import Set, Dict, List, Optional
from datetime import datetime
from enum import Enum


class AttractorBasin(str, Enum):
    """Cognitive attractor basins in the Dionysus consciousness model."""

    COGNITIVE_SCIENCE = "cognitive_science"
    CONSCIOUSNESS = "consciousness"
    SYSTEMS_THEORY = "systems_theory"
    MACHINE_LEARNING = "machine_learning"
    PHILOSOPHY = "philosophy"
    NEUROSCIENCE = "neuroscience"
    SOFTWARE_ENGINEERING = "software_engineering"
    ACTIVE_INFERENCE = "active_inference"


class AttractorBasinTracker:
    """Tracks attractor basin transitions during Ralph orchestration.

    Monitors which cognitive domains are activated during iteration cycles,
    enabling:
    - Domain-specific reasoning patterns
    - Cross-domain insight detection
    - Cognitive load balancing
    - Metacognitive awareness
    """

    def __init__(self, enabled: bool = True):
        """Initialize attractor basin tracker.

        Args:
            enabled: Whether tracking is enabled
        """
        self.enabled = enabled
        self._active_basins: Set[AttractorBasin] = set()
        self._transition_history: List[Dict] = []
        self._basin_activation_counts: Dict[AttractorBasin, int] = {
            basin: 0 for basin in AttractorBasin
        }

    def activate_basin(self, basin: AttractorBasin, reason: Optional[str] = None) -> None:
        """Activate an attractor basin.

        Args:
            basin: Basin to activate
            reason: Why this basin is being activated
        """
        if not self.enabled:
            return

        if basin not in self._active_basins:
            self._active_basins.add(basin)
            self._basin_activation_counts[basin] += 1

            self._transition_history.append({
                "timestamp": datetime.now().isoformat(),
                "action": "activate",
                "basin": basin.value,
                "reason": reason,
                "active_count": len(self._active_basins)
            })

    def deactivate_basin(self, basin: AttractorBasin, reason: Optional[str] = None) -> None:
        """Deactivate an attractor basin.

        Args:
            basin: Basin to deactivate
            reason: Why this basin is being deactivated
        """
        if not self.enabled:
            return

        if basin in self._active_basins:
            self._active_basins.remove(basin)

            self._transition_history.append({
                "timestamp": datetime.now().isoformat(),
                "action": "deactivate",
                "basin": basin.value,
                "reason": reason,
                "active_count": len(self._active_basins)
            })

    def infer_basins_from_task(self, task_description: str) -> Set[AttractorBasin]:
        """Infer likely attractor basins from task description.

        Args:
            task_description: Task being orchestrated

        Returns:
            Set of inferred basins
        """
        if not self.enabled:
            return set()

        basins = set()
        task_lower = task_description.lower()

        # Keyword-based inference (simple heuristic)
        keywords_map = {
            AttractorBasin.SOFTWARE_ENGINEERING: [
                "code", "implement", "refactor", "api", "function", "class", "test"
            ],
            AttractorBasin.MACHINE_LEARNING: [
                "model", "train", "inference", "neural", "learning", "prediction"
            ],
            AttractorBasin.COGNITIVE_SCIENCE: [
                "cognition", "reasoning", "decision", "metacognition", "awareness"
            ],
            AttractorBasin.CONSCIOUSNESS: [
                "consciousness", "awareness", "attention", "perception", "qualia"
            ],
            AttractorBasin.SYSTEMS_THEORY: [
                "system", "architecture", "integration", "orchestration", "coordination"
            ],
            AttractorBasin.ACTIVE_INFERENCE: [
                "inference", "belief", "prediction", "surprise", "free energy"
            ],
            AttractorBasin.PHILOSOPHY: [
                "philosophy", "epistemology", "ontology", "phenomenology"
            ],
            AttractorBasin.NEUROSCIENCE: [
                "neural", "brain", "neuroscience", "cortex", "synapse"
            ]
        }

        for basin, keywords in keywords_map.items():
            if any(keyword in task_lower for keyword in keywords):
                basins.add(basin)

        # Default to software engineering if no clear inference
        if not basins:
            basins.add(AttractorBasin.SOFTWARE_ENGINEERING)

        return basins

    def get_active_basins(self) -> Set[AttractorBasin]:
        """Get currently active attractor basins.

        Returns:
            Set of active basins
        """
        return self._active_basins.copy()

    def get_basin_statistics(self) -> Dict[str, any]:
        """Get statistics on basin activations.

        Returns:
            Statistics dictionary
        """
        return {
            "active_basins": [b.value for b in self._active_basins],
            "activation_counts": {
                b.value: count for b, count in self._basin_activation_counts.items()
            },
            "transition_count": len(self._transition_history),
            "enabled": self.enabled
        }

    def get_transition_history(self) -> List[Dict]:
        """Get full transition history.

        Returns:
            List of transition events
        """
        return self._transition_history.copy()
