"""
Multi-Agent Stack Demo & Orchestrator
======================================

Interactive demonstration of the complete 3-layer agent stack.
Shows how requests flow through the strata and how layers coordinate.

Features:
- End-to-end request processing demonstration
- Multi-layer orchestration
- Visual flow tracking
- Example scenarios
"""

import marimo

__generated_with = "0.9.14"
app = marimo.App(width="full")


@app.cell
def __():
    import marimo as mo
    import sys
    from pathlib import Path

    # Add parent directory to path for imports
    repo_root = Path.cwd()
    if repo_root.name not in ['marimo_agents', 'multi-agent-defer-queue']:
        repo_root = repo_root.parent
    if repo_root.name == 'marimo_agents':
        repo_root = repo_root.parent
    sys.path.insert(0, str(repo_root))

    from marimo_agents.utils.defer_bridge import DeferQueueBridge, Classification

    mo.md("# 🚀 Multi-Agent Stack Demo")
    return mo, DeferQueueBridge, Classification, Path, sys


@app.cell
def __(mo):
    mo.md("""
    ## Welcome to the Marimo Agent Stacking Demonstration

    This notebook demonstrates **AI strata** through **agent call surface stacking**
    implemented as **infrastructure as code** using marimo notebooks.

    ### What You'll See

    1. **Three-layer agent architecture** - Operational, Tactical, Strategic
    2. **Intelligent routing** - Requests flow through appropriate layers
    3. **Defer queue integration** - Value preservation across time
    4. **Infrastructure as code** - Everything defined in marimo notebooks

    ### The Stack

    ```
    Layer 3: Strategic  → Cross-temporal analysis, collective intelligence
         ↕
    Layer 2: Tactical   → Pattern detection, timing coordination
         ↕
    Layer 1: Operational → Immediate processing, classification
         ↕
         Users
    ```
    """)
    return


@app.cell
def __(mo):
    mo.md("## Example Scenarios")
    return


@app.cell
def __(mo):
    scenarios = {
        'Critical Bug': {
            'request': 'URGENT: Production server down - database connection failing for all users',
            'expected_path': 'Layer 1 (immediate processing)',
            'expected_classification': 'operational/immediate/agent-capable'
        },
        'Feature Request': {
            'request': 'Add dark mode toggle to user settings page with theme persistence',
            'expected_path': 'Layer 1 → Defer Queue → Layer 2 (tactical review)',
            'expected_classification': 'tactical/soon/agent-capable'
        },
        'Strategic Initiative': {
            'request': 'Explore migration from monolith to microservices architecture for scalability',
            'expected_path': 'Layer 1 → Defer Queue → Layer 2 → Layer 3 (strategic analysis)',
            'expected_classification': 'strategic/eventual/human-only'
        },
        'Research Task': {
            'request': 'Investigate latest ML frameworks for potential adoption in our AI pipeline',
            'expected_path': 'Layer 1 → Defer Queue → Layer 2 → Layer 3',
            'expected_classification': 'strategic/eventual/investigative'
        },
        'Optimization': {
            'request': 'Optimize database queries in the user authentication flow - current latency 500ms',
            'expected_path': 'Layer 1 → Defer Queue → Layer 2 (tactical)',
            'expected_classification': 'tactical/soon/agent-capable'
        }
    }

    scenario_select = mo.ui.dropdown(
        options=list(scenarios.keys()),
        value=list(scenarios.keys())[0],
        label='Select a scenario:'
    )

    mo.vstack([
        mo.md("### Choose a Scenario"),
        scenario_select
    ])
    return scenario_select, scenarios


@app.cell
def __(scenario_select, scenarios, mo):
    selected_scenario = scenarios[scenario_select.value]

    mo.callout(
        mo.vstack([
            mo.md(f"### Scenario: {scenario_select.value}"),
            mo.md(f"**Request:** {selected_scenario['request']}"),
            mo.md(f"**Expected Path:** {selected_scenario['expected_path']}"),
            mo.md(f"**Expected Classification:** `{selected_scenario['expected_classification']}`")
        ]),
        kind='info'
    )
    return (selected_scenario,)


@app.cell
def __(mo):
    mo.md("## Process Through the Stack")
    return


@app.cell
def __(mo):
    process_scenario_button = mo.ui.button(
        label="▶️ Process Scenario Through Stack",
        on_click=lambda: None
    )

    mo.hstack([process_scenario_button])
    return (process_scenario_button,)


@app.cell
def __(DeferQueueBridge, process_scenario_button, selected_scenario, mo):
    # Process the scenario
    processing_result = None

    if process_scenario_button.value:
        bridge = DeferQueueBridge()

        # Step 1: Classify
        classification = bridge.classify(selected_scenario['request'])

        # Step 2: Route decision
        if classification.is_immediate():
            action = 'processed_immediately'
            layer = 1
            next_step = 'Complete - processed at Layer 1'
        elif classification.value == 'strategic':
            action = 'deferred_for_strategic_analysis'
            layer = 1
            next_step = 'Deferred → Layer 2 → Layer 3 (Strategic Analysis)'
        else:
            action = 'deferred_for_tactical_review'
            layer = 1
            next_step = 'Deferred → Layer 2 (Tactical Review)'

        # Step 3: Defer if needed
        item_id = None
        if action.startswith('deferred'):
            item_id = bridge.defer_item(
                title=f"Demo: {selected_scenario['request'][:50]}",
                content=selected_scenario['request'],
                classification=classification
            )

        processing_result = {
            'classification': classification,
            'action': action,
            'layer': layer,
            'next_step': next_step,
            'item_id': item_id
        }

    if processing_result:
        c = processing_result['classification']

        mo.vstack([
            mo.md("### Processing Result"),
            mo.ui.table({
                'Property': ['Classification Value', 'Urgency', 'Authority', 'Confidence', 'Action', 'Processing Layer', 'Next Step'],
                'Value': [
                    c.value,
                    c.urgency,
                    c.authority,
                    f"{c.confidence:.2f}",
                    processing_result['action'].replace('_', ' ').title(),
                    f"Layer {processing_result['layer']}",
                    processing_result['next_step']
                ]
            }),
            mo.md(f"**Item ID:** `{processing_result['item_id']}`") if processing_result['item_id'] else mo.md("")
        ])
    else:
        mo.md("*Click the button above to process the scenario*")
    return bridge, processing_result


@app.cell
def __(mo):
    mo.md("## Flow Visualization")
    return


@app.cell
def __(processing_result, mo):
    if processing_result:
        c = processing_result['classification']

        # Create a visual flow diagram
        if c.is_immediate():
            flow = """
            ```
            Request
              ↓
            Layer 1: Operational
              ↓
            ✓ Processed Immediately
            ```
            """
        elif c.value == 'strategic':
            flow = """
            ```
            Request
              ↓
            Layer 1: Operational
              ↓ (defer)
            Defer Queue
              ↓
            Layer 2: Tactical
              ↓ (escalate)
            Layer 3: Strategic
              ↓
            Strategic Analysis & Insights
            ```
            """
        else:
            flow = """
            ```
            Request
              ↓
            Layer 1: Operational
              ↓ (defer)
            Defer Queue
              ↓
            Layer 2: Tactical
              ↓ (activate or escalate)
            Processing or Layer 3
            ```
            """

        mo.md(flow)
    else:
        mo.md("*Process a scenario to see the flow*")
    return (flow,)


@app.cell
def __(mo):
    mo.md("## Custom Request Processing")
    return


@app.cell
def __(mo):
    custom_request = mo.ui.text_area(
        label="Enter a custom request:",
        placeholder="Example: Fix memory leak in background worker service",
        full_width=True
    )

    custom_process_button = mo.ui.button(
        label="Process Custom Request"
    )

    mo.vstack([custom_request, custom_process_button])
    return custom_process_button, custom_request


@app.cell
def __(DeferQueueBridge, custom_process_button, custom_request, mo):
    custom_result = None

    if custom_process_button.value and custom_request.value:
        bridge_custom = DeferQueueBridge()
        custom_classification = bridge_custom.classify(custom_request.value)

        custom_result = {
            'request': custom_request.value,
            'classification': custom_classification
        }

    if custom_result:
        c = custom_result['classification']

        mo.vstack([
            mo.md("### Custom Request Classification"),
            mo.ui.table({
                'Property': ['Request', 'Value', 'Urgency', 'Authority', 'Confidence'],
                'Result': [
                    custom_result['request'][:80] + '...' if len(custom_result['request']) > 80 else custom_result['request'],
                    c.value,
                    c.urgency,
                    c.authority,
                    f"{c.confidence:.2f}"
                ]
            }),
            mo.callout(
                mo.md(f"**Routing:** This would be {'processed immediately at Layer 1' if c.is_immediate() else 'deferred to Layer 2 for tactical review' if c.value == 'tactical' else 'deferred and escalated to Layer 3 for strategic analysis'}"),
                kind='success' if c.is_immediate() else 'info'
            )
        ])
    else:
        mo.md("*Enter a custom request and click 'Process Custom Request'*")
    return bridge_custom, c, custom_classification, custom_result


@app.cell
def __(mo):
    mo.md("## Architecture Highlights")
    return


@app.cell
def __(mo):
    mo.md("""
    ### Key Innovations

    #### 1. **Layered Marimo Notebooks as AI Strata**
    Each layer is a separate marimo notebook that:
    - Exposes agent APIs
    - Maintains persistent state
    - Runs independently
    - Coordinates via defer queue

    #### 2. **Agent Call Surface Stacking**
    Layers build on each other:
    ```python
    # Layer 1 exposes operational API
    from layer_1_operational import operational_agent
    result = operational_agent.process(request)

    # Layer 2 coordinates across deferred items
    from layer_2_tactical import tactical_coordinator
    review = tactical_coordinator.review_queue()

    # Layer 3 performs strategic analysis
    from layer_3_strategic import strategic_analyzer
    analysis = strategic_analyzer.analyze_corpus()
    ```

    #### 3. **Infrastructure as Code**
    The entire agent stack is defined in version-controlled marimo notebooks:
    - `layer_1_operational.py` - Entry point agent
    - `layer_2_tactical.py` - Coordination layer
    - `layer_3_strategic.py` - Analysis layer
    - `dashboard.py` - Monitoring surface
    - `demo_orchestrator.py` - This orchestrator

    #### 4. **Defer Queue as Inter-Strata Communication**
    Instead of tight coupling, layers communicate asynchronously:
    - Layer 1 defers non-urgent items
    - Layer 2 reviews and coordinates
    - Layer 3 analyzes patterns
    - All via the defer queue infrastructure

    ### Benefits

    - ✅ **Temporal Decoupling** - Layers don't need to be available simultaneously
    - ✅ **Value Preservation** - No intelligence loss due to timing mismatches
    - ✅ **Visual Development** - Interactive notebooks for each layer
    - ✅ **Reproducible** - Infrastructure defined as code
    - ✅ **Composable** - Import and stack layers as needed
    - ✅ **Observable** - Real-time monitoring and debugging
    """)
    return


@app.cell
def __(mo):
    mo.md("## Next Steps")
    return


@app.cell
def __(mo):
    mo.md("""
    ### Try It Yourself

    1. **Run Individual Layers**
       ```bash
       marimo edit marimo_agents/layers/layer_1_operational.py
       marimo edit marimo_agents/layers/layer_2_tactical.py
       marimo edit marimo_agents/layers/layer_3_strategic.py
       ```

    2. **Monitor the Stack**
       ```bash
       marimo edit marimo_agents/dashboard.py
       ```

    3. **Process Custom Requests**
       - Use the "Custom Request Processing" section above
       - Try different types of requests
       - Observe classification and routing decisions

    4. **Integrate with Your Own Agents**
       ```python
       from marimo_agents.utils.defer_bridge import DeferQueueBridge
       from marimo_agents.layers.layer_1_operational import operational_agent

       # Process through the stack
       result = operational_agent.process("Your request here")
       ```

    ### Further Development

    - Add more sophisticated classification (ML-based)
    - Implement semantic triggers using embeddings
    - Create federated defer queues across systems
    - Build agent frameworks (LangChain, AutoGen, CrewAI) integration
    - Extend knowledge graph capabilities
    """)
    return


if __name__ == "__main__":
    app.run()
