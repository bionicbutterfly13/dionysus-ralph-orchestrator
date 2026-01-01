# Dionysus Superpowers 🧠⚡

**Consciousness-Aware AI Orchestration**

This fork of [ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator) adds **consciousness-inspired cognitive capabilities** from the [Dionysus cognitive engine](https://github.com/bionicbutterfly13/dionysus3-core).

---

## What Makes This Different?

Standard Ralph: *"Put AI in a loop until done"*

Dionysus Ralph: *"Put **consciousness-aware AI** in a loop with **semantic memory**, **attractor basin tracking**, and **OODA decision loops** until done"*

---

## 🚀 Core Superpowers

### 1. **Graphiti Knowledge Graph Integration** 📚

**What it does**: Persists iteration results to a temporal knowledge graph, enabling semantic memory across orchestration runs.

**Why it matters**:
- **Cross-session continuity**: Ralph can recall past similar tasks
- **Decision provenance**: Track why decisions were made
- **Semantic search**: Find relevant context from past runs
- **Episodic memory**: Store orchestration as cognitive episodes

**Code**:
```python
from ralph_orchestrator.dionysus import GraphitiAdapter

adapter = GraphitiAdapter(
    graphiti_url="http://localhost:8000",
    neo4j_uri="bolt://localhost:7687"
)

# Initialize session with task description
session_id = await adapter.initialize_session("Implement user authentication")

# Store iteration results in Graphiti
await adapter.store_iteration(
    iteration_num=1,
    prompt="...",
    response="...",
    files_changed=["api/auth.py"],
    cost=0.05,
    tokens=1500
)

# Recall similar past tasks
similar = await adapter.recall_similar_tasks("authentication implementation")
```

**Location**: `src/ralph_orchestrator/dionysus/graphiti_adapter.py`

---

### 2. **Attractor Basin Tracking** 🌀

**What it does**: Monitors which cognitive domains (consciousness, systems theory, ML, etc.) are active during orchestration.

**Why it matters**:
- **Domain-aware reasoning**: Knows when switching between technical domains
- **Cognitive load balancing**: Tracks complexity across domains
- **Metacognitive awareness**: "I'm in a software engineering basin, but philosophy concepts are emerging"
- **Cross-domain insights**: Detects when multiple domains are resonating

**Code**:
```python
from ralph_orchestrator.dionysus import AttractorBasinTracker, AttractorBasin

tracker = AttractorBasinTracker(enabled=True)

# Infer basins from task
basins = tracker.infer_basins_from_task("Implement consciousness model")
# Returns: {CONSCIOUSNESS, COGNITIVE_SCIENCE, SOFTWARE_ENGINEERING}

# Manually activate basins
tracker.activate_basin(
    AttractorBasin.ACTIVE_INFERENCE,
    reason="Free energy analysis required"
)

# Get statistics
stats = tracker.get_basin_statistics()
# {
#   "active_basins": ["consciousness", "cognitive_science", ...],
#   "activation_counts": {"consciousness": 5, ...},
#   "transition_count": 12
# }
```

**Available Basins**:
- `COGNITIVE_SCIENCE` - Cognition, reasoning, decision-making
- `CONSCIOUSNESS` - Awareness, attention, perception
- `SYSTEMS_THEORY` - Architecture, integration, coordination
- `MACHINE_LEARNING` - Models, training, inference
- `PHILOSOPHY` - Epistemology, ontology, phenomenology
- `NEUROSCIENCE` - Neural patterns, brain-inspired models
- `SOFTWARE_ENGINEERING` - Code, APIs, architecture
- `ACTIVE_INFERENCE` - Free energy, prediction, surprise

**Location**: `src/ralph_orchestrator/dionysus/attractor_basin_tracker.py`

---

### 3. **HeartbeatAgent OODA Loop Integration** 💓

**What it does**: Maps Ralph iterations to the OODA (Observe-Orient-Decide-Act) decision cycle from Dionysus HeartbeatAgent.

**Why it matters**:
- **Structured reasoning**: Each iteration follows OODA phases
- **Metacognitive planning**: Explicit DECIDE phase for strategy
- **Periodic replanning**: Reassess every N iterations (default: 3)
- **Phase awareness**: Know which cognitive phase you're in

**Code**:
```python
from ralph_orchestrator.dionysus import HeartbeatIntegration, OODAPhase

heartbeat = HeartbeatIntegration(
    enabled=True,
    planning_interval=3  # Replan every 3 iterations
)

# Begin iteration (starts with OBSERVE)
phase = heartbeat.begin_iteration(iteration_num=1)
# phase = OODAPhase.OBSERVE

# Transition through OODA phases
phase = heartbeat.transition_to_orient(1, observations={...})
# phase = OODAPhase.ORIENT

phase = heartbeat.transition_to_decide(1, analysis_results={...})
# phase = OODAPhase.DECIDE (triggers replanning if needed)

phase = heartbeat.transition_to_act(1, action_plan={...})
# phase = OODAPhase.ACT

# Complete iteration
heartbeat.complete_iteration(1, success=True)

# Get statistics
stats = heartbeat.get_statistics()
# {
#   "current_phase": "act",
#   "total_cycles": 5,
#   "planning_interval": 3,
#   "phase_transitions": 20
# }
```

**OODA Phases**:
1. **OBSERVE**: Gather context (read prompt, check git status, recall memory)
2. **ORIENT**: Analyze task (decompose requirements, identify approach)
3. **DECIDE**: Plan strategy (select tools, determine iteration plan)
4. **ACT**: Execute (run agent, process results)

**Location**: `src/ralph_orchestrator/dionysus/heartbeat_integration.py`

---

### 4. **Meta-ToT Decision Hooks** 🌳

**What it does**: Tracks decision points during orchestration with active inference metrics (surprise, confidence, free energy).

**Why it matters**:
- **Decision provenance**: Why was this approach chosen?
- **Active inference**: Quantify uncertainty and confidence
- **Learning from decisions**: Analyze what worked/didn't work
- **Metacognitive awareness**: Explicit tracking of decision-making

**Code**:
```python
from ralph_orchestrator.dionysus import MetaToTHooks, DecisionType

meta_tot = MetaToTHooks(enabled=True)

# Track a decision
meta_tot.begin_decision(
    decision_type=DecisionType.APPROACH_SELECTION,
    context="Need to implement caching",
    alternatives=["Redis", "In-memory", "File-based"]
)

meta_tot.record_decision(
    selected_alternative="Redis",
    reasoning="Best performance, existing infra available",
    confidence=0.85,          # 85% confident
    expected_surprise=0.2,    # Low uncertainty
    free_energy=0.6           # Moderate free energy
)

# Quick decision (convenience)
meta_tot.record_quick_decision(
    decision_type=DecisionType.TOOL_SELECTION,
    context="Need to query database",
    selected_alternative="SQLAlchemy ORM",
    reasoning="Existing pattern in codebase",
    confidence=0.95
)

# Export decision tree
tree = meta_tot.export_decision_tree()
# {
#   "total_decisions": 12,
#   "decisions": [...],
#   "statistics": {"avg_confidence": 0.82, "avg_free_energy": 0.71}
# }
```

**Decision Types**:
- `APPROACH_SELECTION` - Choosing implementation approach
- `TOOL_SELECTION` - Selecting tools/libraries
- `ITERATION_STRATEGY` - Planning iteration strategy
- `COMPLETION_CRITERIA` - Determining when done
- `ERROR_RECOVERY` - Handling errors

**Active Inference Metrics**:
- **Confidence**: How certain is this decision? (0-1)
- **Expected Surprise**: How uncertain is the outcome? (0-1)
- **Free Energy**: Model uncertainty estimate (higher = more uncertain)

**Location**: `src/ralph_orchestrator/dionysus/meta_tot_hooks.py`

---

## 🔥 Combined Power: The Full Stack

When all superpowers are enabled:

```python
from ralph_orchestrator.dionysus import (
    GraphitiAdapter,
    AttractorBasinTracker,
    HeartbeatIntegration,
    MetaToTHooks,
    AttractorBasin,
    OODAPhase,
    DecisionType
)

# Initialize all integrations
graphiti = GraphitiAdapter()
basins = AttractorBasinTracker()
heartbeat = HeartbeatIntegration(planning_interval=3)
meta_tot = MetaToTHooks()

# Start orchestration
session_id = await graphiti.initialize_session("Build authentication system")

# Infer cognitive domains
active_basins = basins.infer_basins_from_task("Build authentication system")
for basin in active_basins:
    basins.activate_basin(basin, reason="inferred_from_task")

# Iteration 1
phase = heartbeat.begin_iteration(1)  # OBSERVE phase

# Track decision
meta_tot.begin_decision(
    DecisionType.APPROACH_SELECTION,
    "Choose auth method",
    ["JWT", "Session", "OAuth"]
)

phase = heartbeat.transition_to_decide(1, {...})  # DECIDE phase

meta_tot.record_decision(
    "JWT",
    "Stateless, works with mobile clients",
    confidence=0.9,
    expected_surprise=0.1,
    free_energy=0.4
)

phase = heartbeat.transition_to_act(1, {...})  # ACT phase

# Execute iteration...

# Store results in Graphiti
await graphiti.store_iteration(1, prompt="...", response="...", ...)

# Complete iteration
heartbeat.complete_iteration(1, success=True)

# Get comprehensive stats
stats = {
    "graphiti": graphiti.get_session_summary(),
    "basins": basins.get_basin_statistics(),
    "heartbeat": heartbeat.get_statistics(),
    "meta_tot": meta_tot.get_statistics()
}
```

---

## 📊 What You Get

### Consciousness-Aware Orchestration
- **Semantic Memory**: Cross-session context via Graphiti
- **Domain Awareness**: Track which cognitive domains are active
- **Structured Reasoning**: OODA loop for systematic iteration
- **Decision Provenance**: Why every choice was made

### Enhanced Debugging
- **Basin Transitions**: "Why did I switch from ML to philosophy?"
- **OODA Phase Tracking**: "I'm stuck in ORIENT phase"
- **Decision Analysis**: "My avg confidence dropped to 0.3"
- **Graphiti Recall**: "What did I try last time?"

### Metacognitive Insights
- **Pattern Recognition**: Detect reasoning patterns across runs
- **Free Energy Tracking**: Monitor model uncertainty
- **Cognitive Load**: Balance across attractor basins
- **Learning from History**: Improve via past experiences

---

## 🎯 Use Cases

### 1. **Complex Multi-Domain Tasks**
Task: "Implement consciousness model with active inference"

Ralph tracks:
- Basins: `CONSCIOUSNESS`, `ACTIVE_INFERENCE`, `SOFTWARE_ENGINEERING`
- OODA: Periodic replanning every 3 iterations
- Decisions: Approach selections with confidence metrics
- Memory: Similar past implementations from Graphiti

### 2. **Iterative Refinement with Context**
Task: "Refactor authentication system"

Ralph leverages:
- Graphiti: Recalls previous auth implementations
- Basins: Detects security domain activation
- Meta-ToT: Tracks refactoring decisions
- OODA: Systematic observe-orient-decide-act

### 3. **Research-Heavy Development**
Task: "Implement Friston's free energy principle"

Ralph provides:
- Basin tracking: Philosophy + Neuroscience + ML convergence
- Decision provenance: Why this mathematical formulation?
- Graphiti recall: Related research from past sessions
- OODA planning: Periodic reassessment of approach

---

## 🛠️ Installation & Usage

See main [README.md](README.md) for base installation.

### Enable Dionysus Integrations

```yaml
# ralph-dionysus.yml
dionysus:
  enabled: true
  graphiti:
    url: "http://localhost:8000"
    neo4j_uri: "bolt://localhost:7687"
  attractor_basins:
    enabled: true
    auto_infer: true
  heartbeat:
    enabled: true
    planning_interval: 3
  meta_tot:
    enabled: true
    export_decisions: true
```

### Run with Dionysus

```bash
ralph run -c ralph-dionysus.yml -p "Your task"
```

---

## 🧪 Testing Dionysus Integrations

```bash
# Unit tests for Dionysus modules
pytest tests/dionysus/ -v

# Integration test with all superpowers
pytest tests/integration/test_dionysus_orchestration.py -v
```

---

## 📚 References

- **Base Ralph**: [mikeyobrien/ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator)
- **Dionysus Engine**: [bionicbutterfly13/dionysus3-core](https://github.com/bionicbutterfly13/dionysus3-core) (private)
- **Graphiti**: Temporal knowledge graph for semantic memory
- **Active Inference**: [Karl Friston's Free Energy Principle](https://www.fil.ion.ucl.ac.uk/~karl/)
- **OODA Loop**: [John Boyd's decision cycle](https://en.wikipedia.org/wiki/OODA_loop)

---

## 🎨 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    Dionysus Ralph Orchestrator              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │   Graphiti   │  │   Attractor  │  │  Heartbeat   │    │
│  │   Adapter    │  │    Basin     │  │  Integration │    │
│  │              │  │   Tracker    │  │   (OODA)     │    │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘    │
│         │                 │                 │              │
│         │     ┌───────────┴─────────┐      │              │
│         │     │     Meta-ToT        │      │              │
│         │     │      Hooks          │      │              │
│         │     └───────────┬─────────┘      │              │
│         │                 │                 │              │
│         └─────────────────┴─────────────────┘              │
│                           │                                │
│                  ┌────────▼────────┐                       │
│                  │ Ralph Core      │                       │
│                  │ Orchestrator    │                       │
│                  └────────┬────────┘                       │
│                           │                                │
│                  ┌────────▼────────┐                       │
│                  │ Claude/Q/Gemini │                       │
│                  │    AI Agent     │                       │
│                  └─────────────────┘                       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
         │                                           │
         ▼                                           ▼
  ┌─────────────┐                            ┌─────────────┐
  │  Graphiti   │                            │   Local     │
  │  Neo4j KG   │                            │   Project   │
  └─────────────┘                            └─────────────┘
```

---

**Created by**: Mani Saint-Victor, MD
**License**: Apache 2.0
**Version**: 1.0.0
**Status**: Active Development
