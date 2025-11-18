# Marimo Agent Stacking - AI Strata Infrastructure

> **Layered marimo notebooks forming AI strata through agent call surface stacking implemented as infrastructure as code**

## Overview

This directory contains a complete implementation of a **3-layer agent architecture** using marimo notebooks as the infrastructure substrate. Each layer is a separate notebook that exposes agent APIs, creating a **stack of agent call surfaces** that coordinate through the defer queue.

## Architecture

```
┌─────────────────────────────────────────────┐
│  Layer 3: Strategic Analyzer                │
│  File: layers/layer_3_strategic.py          │
│  API: strategic_analyzer.analyze_corpus()   │
│  Role: Cross-temporal intelligence          │
└─────────────────────────────────────────────┘
                  ↑ escalation
┌─────────────────────────────────────────────┐
│  Layer 2: Tactical Coordinator              │
│  File: layers/layer_2_tactical.py           │
│  API: tactical_coordinator.review_queue()   │
│  Role: Pattern detection & timing           │
└─────────────────────────────────────────────┘
                  ↑ deferral
┌─────────────────────────────────────────────┐
│  Layer 1: Operational Agent                 │
│  File: layers/layer_1_operational.py        │
│  API: operational_agent.process()           │
│  Role: Immediate processing & routing       │
└─────────────────────────────────────────────┘
```

## Files

| File | Purpose | Type |
|------|---------|------|
| `layers/layer_1_operational.py` | Entry-point agent for immediate processing | Agent Layer |
| `layers/layer_2_tactical.py` | Coordination and pattern detection | Agent Layer |
| `layers/layer_3_strategic.py` | Strategic analysis and intelligence | Agent Layer |
| `dashboard.py` | Monitoring and system status | Dashboard |
| `demo_orchestrator.py` | Interactive demonstration | Demo |
| `utils/defer_bridge.py` | Python bridge to bash defer queue | Utility |

## Quick Start

### 1. Run the Demo

```bash
cd multi-agent-defer-queue
marimo edit marimo_agents/demo_orchestrator.py
```

This opens an interactive notebook showing:
- Example scenarios
- Request flow through layers
- Classification and routing
- Custom request processing

### 2. View the Dashboard

```bash
marimo edit marimo_agents/dashboard.py
```

Real-time monitoring of:
- Queue statistics
- Layer health
- Distribution by category/urgency/authority
- Recent items

### 3. Interact with Individual Layers

```bash
# Layer 1: Operational
marimo edit marimo_agents/layers/layer_1_operational.py

# Layer 2: Tactical
marimo edit marimo_agents/layers/layer_2_tactical.py

# Layer 3: Strategic
marimo edit marimo_agents/layers/layer_3_strategic.py
```

## Key Concepts

### 1. **Marimo Notebooks as Infrastructure**

Each notebook is infrastructure code that:
- Defines agent behavior
- Exposes APIs
- Maintains state
- Provides UI controls

### 2. **Agent Call Surface Stacking**

Layers expose callable APIs that other layers can use:

```python
# Import from another notebook
from marimo_agents.layers.layer_1_operational import operational_agent

# Call the agent surface API
result = operational_agent.process("Fix critical bug")
```

### 3. **Defer Queue as Inter-Strata Communication**

Instead of direct layer-to-layer calls, layers communicate asynchronously via the defer queue:

```python
# Layer 1 defers to Layer 2
item_id = bridge.defer_item(
    title="Feature request",
    content=request,
    classification=classification
)

# Layer 2 reviews deferred items
items = bridge.review_deferred(category='tactical')

# Layer 3 analyzes patterns
analysis = strategic_analyzer.analyze_corpus()
```

### 4. **Infrastructure as Code Benefits**

- ✅ **Version controlled** - All agent logic in git
- ✅ **Reproducible** - Run anywhere with marimo
- ✅ **Visual** - See agent decisions in real-time
- ✅ **Interactive** - Tune and experiment live
- ✅ **Composable** - Import and stack as needed

## Usage Examples

### Example 1: Process a Request

```python
from marimo_agents.layers.layer_1_operational import operational_agent

# Process a request through Layer 1
result = operational_agent.process(
    "Add dark mode feature to user settings"
)

# Check what happened
print(f"Action: {result['action']}")
print(f"Classification: {result['classification']}")
if result['item_id']:
    print(f"Deferred as: {result['item_id']}")
```

### Example 2: Review Defer Queue

```python
from marimo_agents.layers.layer_2_tactical import tactical_coordinator

# Review tactical items
results = tactical_coordinator.review_queue(category='tactical')

# See what's ready to activate
print(f"Ready to activate: {len(results['ready_to_activate'])}")
print(f"Patterns detected: {len(results['patterns'])}")
```

### Example 3: Strategic Analysis

```python
from marimo_agents.layers.layer_3_strategic import strategic_analyzer

# Analyze the corpus
analysis = strategic_analyzer.analyze_corpus()

# Get insights
print(f"Insights: {len(analysis['insights'])}")
print(f"Recommendations: {len(analysis['recommendations'])}")
for rec in analysis['recommendations']:
    print(f"  - {rec['title']}: {rec['description']}")
```

### Example 4: Monitor the Stack

```python
from marimo_agents.utils.defer_bridge import DeferQueueBridge

bridge = DeferQueueBridge()
stats = bridge.get_queue_stats()

print(f"Total items: {stats['total']}")
print(f"Strategic: {stats['by_category']['strategic']}")
print(f"Tactical: {stats['by_category']['tactical']}")
print(f"Operational: {stats['by_category']['operational']}")
```

## API Reference

### Layer 1: Operational Agent

```python
from marimo_agents.layers.layer_1_operational import operational_agent

# Process a request
result = operational_agent.process(request: str, context: dict = None)

# Get deferred items
items = operational_agent.get_deferred_items()

# Get statistics
stats = operational_agent.get_stats()
```

### Layer 2: Tactical Coordinator

```python
from marimo_agents.layers.layer_2_tactical import tactical_coordinator

# Review defer queue
results = tactical_coordinator.review_queue(category: str = None)

# Activate an item
success = tactical_coordinator.activate_item(item_id: str, route_to: str = "human")

# Escalate to strategic
tactical_coordinator.escalate_to_strategic(items: list)
```

### Layer 3: Strategic Analyzer

```python
from marimo_agents.layers.layer_3_strategic import strategic_analyzer

# Analyze corpus
analysis = strategic_analyzer.analyze_corpus()

# Get knowledge graph
kg = strategic_analyzer.get_knowledge_graph()

# Access insights
insights = strategic_analyzer.strategic_insights
```

### Utils: Defer Queue Bridge

```python
from marimo_agents.utils.defer_bridge import DeferQueueBridge

bridge = DeferQueueBridge()

# Classify content
classification = bridge.classify(content: str, sender: str = "agent")

# Defer an item
item_id = bridge.defer_item(
    title: str,
    content: str,
    classification: Classification = None,
    triggers: list = None
)

# Review deferred items
items = bridge.review_deferred(
    category: str = None,
    older_than: str = None,
    trigger: str = None
)

# Activate an item
success = bridge.activate_item(item_id: str, route_to: str = "human")

# Get statistics
stats = bridge.get_queue_stats()
```

## Integration with Other Systems

### LangChain Integration

```python
from langchain.agents import Agent
from marimo_agents.layers.layer_1_operational import operational_agent

class DeferCapableAgent(Agent):
    def run(self, task):
        # Process through the defer queue stack
        result = operational_agent.process(task)

        if result['action'] == 'processed_immediately':
            return self.execute_task(task)
        else:
            return f"Deferred: {result['item_id']}"
```

### AutoGen Integration

```python
from autogen import AssistantAgent
from marimo_agents.utils.defer_bridge import DeferQueueBridge

bridge = DeferQueueBridge()

def should_defer(message):
    classification = bridge.classify(message)
    return classification.is_deferred()

# Use in AutoGen agent logic
if should_defer(user_message):
    bridge.defer_item("AutoGen task", user_message)
```

## Design Patterns

### Pattern 1: Layer Stacking

Each layer imports and builds on lower layers:

```python
# In layer_2_tactical.py
from marimo_agents.layers.layer_1_operational import operational_agent

# Layer 2 can access Layer 1's deferred items
layer_1_deferrals = operational_agent.get_deferred_items()
```

### Pattern 2: Temporal Decoupling

Layers don't need to be active simultaneously:

```python
# Layer 1 can defer at time T1
item_id = defer_item(...)

# Layer 2 can review at time T2
items = review_deferred()

# Layer 3 can analyze at time T3
analysis = analyze_corpus()
```

### Pattern 3: Progressive Complexity

- **Layer 1**: Simple classification and routing
- **Layer 2**: Pattern detection and coordination
- **Layer 3**: Cross-temporal analysis and strategy

### Pattern 4: Observable Infrastructure

Every layer provides:
- Visual UI (marimo notebook)
- Programmatic API (Python functions)
- Real-time feedback (reactive updates)

## Advanced Topics

### Multi-Agent Coordination

```python
# Multiple Layer 1 agents can feed into one Layer 2
from marimo_agents.layers.layer_1_operational import operational_agent

# Create specialized agents
auth_agent = create_specialized_agent("authentication")
api_agent = create_specialized_agent("api")

# Both defer to the same tactical layer
auth_result = operational_agent.process(auth_task)
api_result = operational_agent.process(api_task)

# Layer 2 coordinates across both
from marimo_agents.layers.layer_2_tactical import tactical_coordinator
coordination = tactical_coordinator.review_queue()
```

### Federated Defer Queues

```python
# Configure multiple defer queues
import os
os.environ['DEFER_QUEUE_DIR'] = '/path/to/federated/queue'

# Now all layers use the federated queue
bridge = DeferQueueBridge()
```

### Custom Classification

```python
from marimo_agents.utils.defer_bridge import Classification

# Override classification
custom_classification = Classification(
    value="strategic",
    urgency="conditional",
    authority="collaborative",
    confidence=0.95
)

# Use in deferral
bridge.defer_item(
    "Custom task",
    content,
    classification=custom_classification
)
```

## Troubleshooting

### Issue: Import errors

**Solution**: Ensure you're running from the repository root:

```bash
cd multi-agent-defer-queue
marimo edit marimo_agents/demo_orchestrator.py
```

### Issue: Bash scripts not found

**Solution**: The utils/defer_bridge.py expects bash scripts in `../scripts/`:

```bash
ls scripts/classify-event.sh  # Should exist
ls scripts/defer-item.sh      # Should exist
```

### Issue: No items in queue

**Solution**: Process some requests first:

```python
from marimo_agents.layers.layer_1_operational import operational_agent
operational_agent.process("Test request")
```

## Development

### Adding a New Layer

1. Create notebook: `layers/layer_N_name.py`
2. Define agent surface class extending `AgentSurface`
3. Implement processing logic
4. Expose instance for imports
5. Update dashboard to monitor it

### Extending Classification

Edit `scripts/classify-event.sh` or create custom classifier:

```python
def custom_classify(content):
    # Your logic here
    return Classification(...)
```

## References

- [Marimo Documentation](https://docs.marimo.io/)
- [Multi-Agent Defer Queue](../README.md)
- [Architecture Documentation](../docs/architecture.md)
- [Contributing Guide](../CONTRIBUTING.md)

## License

MIT License - Same as parent project
