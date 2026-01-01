"""Dionysus Consciousness Integration for Ralph Orchestrator.

This module provides consciousness-aware orchestration capabilities through:
- Graphiti knowledge graph integration for semantic memory
- Attractor basin tracking for cognitive state management
- HeartbeatAgent OODA loop integration
- Meta-ToT decision tree hooks

Author: Mani Saint-Victor, MD
License: Apache 2.0
"""

__version__ = "1.0.0"

from .graphiti_adapter import GraphitiAdapter
from .attractor_basin_tracker import AttractorBasinTracker
from .heartbeat_integration import HeartbeatIntegration
from .meta_tot_hooks import MetaToTHooks

__all__ = [
    "GraphitiAdapter",
    "AttractorBasinTracker",
    "HeartbeatIntegration",
    "MetaToTHooks",
]
