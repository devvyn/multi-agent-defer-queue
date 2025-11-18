# Marimo Agent Stacking - Quick Start Guide

Get up and running with AI strata in 5 minutes!

## Prerequisites

```bash
# Install marimo
pip install marimo

# Verify installation
marimo --version
```

## Step 1: Run the Integration Test

Verify everything is working:

```bash
cd multi-agent-defer-queue
python3 marimo_agents/test_integration.py
```

You should see:
```
🎉 All tests passed!
```

## Step 2: Launch the Demo

Open the interactive demo:

```bash
marimo edit marimo_agents/demo_orchestrator.py
```

This opens in your browser showing:
- Example scenarios
- Request flow visualization
- Interactive processing

### Try These:

1. **Select a scenario** from the dropdown
2. **Click "Process Scenario Through Stack"**
3. **Watch the classification and routing**
4. **Try custom requests** in the custom section

## Step 3: View the Dashboard

Monitor the entire stack:

```bash
marimo edit marimo_agents/dashboard.py
```

Shows:
- Real-time queue statistics
- Distribution by category/urgency/authority
- Layer health indicators
- Recent items

## Step 4: Interact with Individual Layers

### Layer 1: Operational Agent

```bash
marimo edit marimo_agents/layers/layer_1_operational.py
```

**Try:**
1. Enter a request in the text area
2. Click "Process Request"
3. See immediate vs deferred decision
4. View processing statistics

### Layer 2: Tactical Coordinator

```bash
marimo edit marimo_agents/layers/layer_2_tactical.py
```

**Try:**
1. Click "Review Defer Queue"
2. See pattern detection
3. View items ready to activate
4. Check escalation candidates

### Layer 3: Strategic Analyzer

```bash
marimo edit marimo_agents/layers/layer_3_strategic.py
```

**Try:**
1. Click "Analyze Strategic Corpus"
2. View cross-temporal patterns
3. See strategic insights
4. Read recommendations

## Step 5: Use Programmatically

Create a Python script:

```python
# my_agent.py
from marimo_agents.utils.defer_bridge import DeferQueueBridge

# Create bridge to defer queue
bridge = DeferQueueBridge()

# Classify a request
classification = bridge.classify("Add dark mode to settings")
print(f"Value: {classification.value}")
print(f"Urgency: {classification.urgency}")

# Defer an item
item_id = bridge.defer_item(
    title="Feature Request",
    content="Add dark mode to settings",
    classification=classification
)
print(f"Deferred as: {item_id}")

# Review queue
items = bridge.review_deferred()
print(f"Queue has {len(items)} items")

# Get statistics
stats = bridge.get_queue_stats()
print(f"Strategic: {stats['by_category']['strategic']}")
print(f"Tactical: {stats['by_category']['tactical']}")
```

Run it:

```bash
python3 my_agent.py
```

## Example Workflows

### Workflow 1: Process Multiple Requests

```python
from marimo_agents.layers.layer_1_operational import operational_agent

requests = [
    "URGENT: Server down",
    "Add dark mode feature",
    "Explore microservices migration"
]

for req in requests:
    result = operational_agent.process(req)
    print(f"{req}: {result['action']}")
```

### Workflow 2: Review and Activate

```python
from marimo_agents.layers.layer_2_tactical import tactical_coordinator

# Review tactical items
results = tactical_coordinator.review_queue(category='tactical')

# Activate ready items
for item in results['ready_to_activate']:
    tactical_coordinator.activate_item(
        item['item'].id,
        route_to='human'
    )
```

### Workflow 3: Strategic Analysis

```python
from marimo_agents.layers.layer_3_strategic import strategic_analyzer

# Analyze corpus
analysis = strategic_analyzer.analyze_corpus()

# Print recommendations
for rec in analysis['recommendations']:
    print(f"[{rec['priority']}] {rec['title']}")
    print(f"  → {rec['action']}")
```

## Architecture Visualization

```
┌─────────────────────────────────────────────┐
│ Layer 3: Strategic Analyzer                 │
│ File: layers/layer_3_strategic.py           │
│ • Cross-temporal analysis                   │
│ • Collective intelligence                   │
│ • Knowledge graph                           │
└─────────────────────────────────────────────┘
              ↑ escalation
┌─────────────────────────────────────────────┐
│ Layer 2: Tactical Coordinator               │
│ File: layers/layer_2_tactical.py            │
│ • Pattern detection                         │
│ • Timing evaluation                         │
│ • Queue management                          │
└─────────────────────────────────────────────┘
              ↑ deferral
┌─────────────────────────────────────────────┐
│ Layer 1: Operational Agent                  │
│ File: layers/layer_1_operational.py         │
│ • Classification                            │
│ • Immediate processing                      │
│ • Routing decisions                         │
└─────────────────────────────────────────────┘
              ↑ requests
```

## Key Concepts

### 1. Infrastructure as Code

Each layer is a marimo notebook = infrastructure code:
- Version controlled
- Reproducible
- Visual
- Interactive

### 2. Agent Call Surface Stacking

Layers expose callable APIs:

```python
# Import a layer
from marimo_agents.layers.layer_1_operational import operational_agent

# Call its API
result = operational_agent.process("request")
```

### 3. Defer Queue as Communication

Layers communicate asynchronously:
- Layer 1 → Defers items
- Layer 2 → Reviews and coordinates
- Layer 3 → Analyzes patterns

No tight coupling!

### 4. Reactive Execution

Marimo's reactive runtime means:
- UI updates automatically
- State persists across interactions
- Changes propagate immediately

## Common Patterns

### Pattern 1: Multi-Agent Coordination

```python
# Multiple agents feed Layer 1
auth_result = operational_agent.process(auth_task)
api_result = operational_agent.process(api_task)

# Layer 2 coordinates across both
results = tactical_coordinator.review_queue()
```

### Pattern 2: Custom Classification

```python
from marimo_agents.utils.defer_bridge import Classification

custom = Classification(
    value="strategic",
    urgency="conditional",
    authority="collaborative",
    confidence=0.95
)

bridge.defer_item("Task", content, classification=custom)
```

### Pattern 3: Trigger-Based Activation

```python
# Defer with triggers
bridge.defer_item(
    "Migration Plan",
    content,
    triggers=["budget-approved", "team-staffed"]
)

# Review with trigger filter
items = bridge.review_deferred(trigger="budget-approved")
```

## Tips & Tricks

### Tip 1: Multiple Notebooks Open

Open all layers simultaneously:

```bash
# Terminal 1
marimo edit marimo_agents/layers/layer_1_operational.py

# Terminal 2
marimo edit marimo_agents/layers/layer_2_tactical.py

# Terminal 3
marimo edit marimo_agents/layers/layer_3_strategic.py

# Terminal 4
marimo edit marimo_agents/dashboard.py
```

Watch requests flow through the stack in real-time!

### Tip 2: Custom Defer Queue Location

```bash
export DEFER_QUEUE_DIR=/path/to/your/queue
marimo edit marimo_agents/demo_orchestrator.py
```

### Tip 3: Edit and Run Simultaneously

Marimo notebooks auto-update when you edit the code. Try:
1. Open a layer in marimo
2. Edit the Python file in your editor
3. Watch marimo re-execute automatically

### Tip 4: Integration with Existing Agents

```python
from your_agent_framework import YourAgent
from marimo_agents.layers.layer_1_operational import operational_agent

class DeferCapableAgent(YourAgent):
    def process(self, task):
        # Route through defer queue
        result = operational_agent.process(task)

        if result['action'] == 'processed_immediately':
            return self.execute(task)
        else:
            return f"Deferred: {result['item_id']}"
```

## Troubleshooting

**Issue**: Can't import marimo_agents
```bash
# Solution: Run from repo root
cd multi-agent-defer-queue
python3 -c "import marimo_agents; print('✓ Import works')"
```

**Issue**: No items in queue
```bash
# Solution: Process some requests first
python3 marimo_agents/test_integration.py
```

**Issue**: Classification not accurate
```bash
# Solution: The classifier is heuristic-based. You can:
# 1. Improve regex patterns in scripts/classify-event.sh
# 2. Use custom Classification objects
# 3. Add ML-based classification
```

**Issue**: Bash scripts not found
```bash
# Solution: Verify scripts directory
ls scripts/classify-event.sh
# Should exist and be executable
```

## Next Steps

1. **Read the full README**: `marimo_agents/README.md`
2. **Explore architecture**: `docs/architecture.md`
3. **Contribute**: `CONTRIBUTING.md`
4. **Customize**: Edit the layer notebooks for your use case

## Resources

- [Marimo Documentation](https://docs.marimo.io/)
- [Multi-Agent Defer Queue Architecture](../docs/architecture.md)
- [Contributing Guide](../CONTRIBUTING.md)
- [Project Roadmap](../.github/ROADMAP.md)

## Get Help

- GitHub Issues: https://github.com/anthropics/claude-code/issues
- Documentation: See `marimo_agents/README.md`
- Examples: See `marimo_agents/demo_orchestrator.py`

---

**You're ready to build layered AI agent stacks! 🚀**
