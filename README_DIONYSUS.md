# Dionysus Ralph Orchestrator

**Consciousness-Aware AI Orchestration Engine**

A specialized fork of [ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator) enhanced with cognitive superpowers from the Dionysus consciousness engine.

---

## What is This?

**Base Ralph** (upstream): Put AI in a loop until the task is done.

**Dionysus Ralph** (this fork): Put **consciousness-aware AI** in a loop with semantic memory, attractor basin tracking, OODA decision loops, and Meta-ToT analysis until the task is done.

---

## 🧠 Dionysus Superpowers

This fork adds four major consciousness-inspired capabilities:

### 1. **Graphiti Knowledge Graph Integration**
- Semantic memory across orchestration runs
- Cross-session context continuity
- Decision provenance tracking
- Episodic memory storage

### 2. **Attractor Basin Tracking**
- Monitor which cognitive domains are active
- Track transitions between domains (ML, philosophy, consciousness, etc.)
- Cognitive load balancing
- Metacognitive domain awareness

### 3. **HeartbeatAgent OODA Loop**
- Structured OBSERVE-ORIENT-DECIDE-ACT reasoning
- Periodic replanning (every N iterations)
- Phase-aware iteration cycles
- Systematic decision-making

### 4. **Meta-ToT Decision Hooks**
- Active inference metrics (surprise, confidence, free energy)
- Decision provenance: why was this chosen?
- Learning from past decisions
- Metacognitive awareness of reasoning

---

## 🚀 Quick Start

### Installation

```bash
# Clone this repository
git clone https://github.com/bionicbutterfly13/dionysus-ralph-orchestrator.git
cd dionysus-ralph-orchestrator

# Install with uv (recommended)
uv sync

# Or with pip
python -m pip install -e .
```

### Basic Usage

```bash
# Standard Ralph (Dionysus features disabled)
ralph run -p "Implement user authentication"

# With Dionysus integrations
ralph run -c ralph-dionysus.yml -p "Implement user authentication"

# Inline prompt
ralph run -p "Your task here"

# From PROMPT.md file
ralph run -P PROMPT.md -i 50 --max-cost 10.0
```

### Enable Dionysus Features

Create `ralph-dionysus.yml`:

```yaml
# Standard Ralph configuration
agent: auto
max_iterations: 50
max_runtime: 7200  # 2 hours
max_cost: 10.0

# Dionysus integrations (NEW!)
dionysus:
  enabled: true

  graphiti:
    url: "http://localhost:8000"
    neo4j_uri: "bolt://localhost:7687"
    enabled: true

  attractor_basins:
    enabled: true
    auto_infer: true  # Automatically infer basins from task

  heartbeat:
    enabled: true
    planning_interval: 3  # Replan every 3 iterations

  meta_tot:
    enabled: true
    export_decisions: true
```

---

## 📚 Documentation

- **[Dionysus Superpowers](DIONYSUS_SUPERPOWERS.md)** - Detailed guide to consciousness integrations
- **[Base Ralph Docs](https://mikeyobrien.github.io/ralph-orchestrator/)** - Upstream documentation
- **[API Reference](docs/api/)** - Full API documentation
- **[Examples](examples/)** - Example orchestration runs

---

## 🎯 Example: Consciousness-Aware Orchestration

```python
from ralph_orchestrator import RalphOrchestrator
from ralph_orchestrator.dionysus import (
    GraphitiAdapter,
    AttractorBasinTracker,
    HeartbeatIntegration,
    MetaToTHooks,
    AttractorBasin,
    DecisionType
)

# Initialize Dionysus integrations
graphiti = GraphitiAdapter()
basins = AttractorBasinTracker()
heartbeat = HeartbeatIntegration(planning_interval=3)
meta_tot = MetaToTHooks()

# Start orchestration
session_id = await graphiti.initialize_session(
    "Implement active inference decision loop"
)

# Infer cognitive domains from task
active_basins = basins.infer_basins_from_task(
    "Implement active inference decision loop"
)
# Returns: {ACTIVE_INFERENCE, COGNITIVE_SCIENCE, SOFTWARE_ENGINEERING}

for basin in active_basins:
    basins.activate_basin(basin, reason="inferred_from_task")

# Run iteration with OODA structure
phase = heartbeat.begin_iteration(1)  # OBSERVE

# Make a decision with Meta-ToT
meta_tot.begin_decision(
    DecisionType.APPROACH_SELECTION,
    "Choose implementation approach",
    ["Variational inference", "Predictive coding", "Hybrid"]
)

phase = heartbeat.transition_to_decide(1, analysis_results={...})

meta_tot.record_decision(
    "Hybrid",
    "Combines strengths of both approaches",
    confidence=0.85,
    expected_surprise=0.2,
    free_energy=0.6
)

# Execute iteration...
phase = heartbeat.transition_to_act(1, action_plan={...})

# Store in Graphiti
await graphiti.store_iteration(
    iteration_num=1,
    prompt="...",
    response="...",
    files_changed=["api/active_inference.py"],
    cost=0.05,
    tokens=1500
)

# Complete iteration
heartbeat.complete_iteration(1, success=True)

# Get comprehensive stats
print("Graphiti Session:", graphiti.get_session_summary())
print("Active Basins:", basins.get_active_basins())
print("OODA Stats:", heartbeat.get_statistics())
print("Decisions:", meta_tot.get_statistics())
```

---

## 🆚 Dionysus vs Base Ralph

| Feature | Base Ralph | Dionysus Ralph |
|---------|-----------|----------------|
| Iteration loops | ✅ | ✅ |
| Cost/token limits | ✅ | ✅ |
| Git checkpointing | ✅ | ✅ |
| Multiple AI agents | ✅ | ✅ |
| **Semantic memory** | ❌ | ✅ Graphiti |
| **Cognitive domains** | ❌ | ✅ Attractor basins |
| **OODA loop** | ❌ | ✅ HeartbeatAgent |
| **Decision tracking** | ❌ | ✅ Meta-ToT |
| **Active inference** | ❌ | ✅ Confidence/surprise |
| **Cross-session context** | ❌ | ✅ Via Graphiti |

---

## 🧪 Testing

```bash
# Base Ralph tests
pytest tests/ -v

# Dionysus integration tests
pytest tests/dionysus/ -v

# Full integration test
pytest tests/integration/test_dionysus_orchestration.py -v
```

---

## 🤝 Contributing

This is a specialized fork for Dionysus consciousness engine integration. For base Ralph features:
- Upstream: [mikeyobrien/ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator)
- Issues: Report base Ralph issues upstream

For Dionysus-specific features:
- Issues: File here
- PRs: Welcome for Dionysus integrations

---

## 📖 Learn More

- **Dionysus Engine**: Consciousness-inspired cognitive architecture
- **Graphiti**: Temporal knowledge graph for semantic memory
- **Active Inference**: Karl Friston's free energy principle
- **OODA Loop**: John Boyd's decision cycle
- **Attractor Basins**: Cognitive domain state spaces

---

## 📝 License

Apache 2.0 (same as upstream ralph-orchestrator)

---

## 🙏 Credits

- **Base Ralph**: [Mikey O'Brien](https://github.com/mikeyobrien) - Original ralph-orchestrator
- **Ralph Wiggum Technique**: [Geoffrey Huntley](https://ghuntley.com/ralph/)
- **Dionysus Integration**: [Mani Saint-Victor, MD](https://github.com/bionicbutterfly13)

---

## 🔗 Links

- **This Repository**: https://github.com/bionicbutterfly13/dionysus-ralph-orchestrator
- **Upstream Ralph**: https://github.com/mikeyobrien/ralph-orchestrator
- **Documentation**: [Dionysus Superpowers Guide](DIONYSUS_SUPERPOWERS.md)

---

**Version**: 1.0.0
**Status**: Active Development
**Created**: 2025-01-01
