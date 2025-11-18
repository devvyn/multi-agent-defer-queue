"""
Layer 1: Operational Agent Surface
===================================

Bottom layer of the agent stack - handles immediate task processing
with intelligent deferral to higher layers.

Capabilities:
- Request classification
- Immediate processing for urgent items
- Deferral of non-urgent items to tactical layer
- Real-time processing metrics
"""

import marimo

__generated_with = "0.9.14"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import sys
    from pathlib import Path

    # Add parent directory to path for imports
    repo_root = Path.cwd()
    if repo_root.name == "layers":
        repo_root = repo_root.parent.parent
    sys.path.insert(0, str(repo_root))

    from marimo_agents.utils.defer_bridge import (
        DeferQueueBridge,
        Classification,
        AgentSurface
    )

    mo.md("# Layer 1: Operational Agent Surface")
    return mo, DeferQueueBridge, Classification, AgentSurface, Path, sys


@app.cell
def __(mo):
    mo.md("""
    ## Role: Immediate Task Processing

    This is the **entry point** for all agent requests in the stack.

    **Decision Flow:**
    1. Classify incoming request
    2. If `urgency == immediate` → Process now
    3. If `urgency != immediate` → Defer to Layer 2 (Tactical)
    4. Track all processing metrics
    """)
    return


@app.cell
def __(DeferQueueBridge, AgentSurface):
    class OperationalAgentSurface(AgentSurface):
        """Layer 1: Operational processing with defer capability"""

        def __init__(self):
            super().__init__(layer=1, name="Operational")
            self.immediate_processed = []
            self.deferred_to_layer2 = []

        def process(self, request: str, context=None):
            """Process a request or defer to Layer 2"""
            # Classify the request
            classification = self.bridge.classify(request)

            result = {
                'layer': self.layer,
                'request': request[:100] + '...' if len(request) > 100 else request,
                'classification': {
                    'value': classification.value,
                    'urgency': classification.urgency,
                    'authority': classification.authority,
                    'confidence': classification.confidence
                },
                'action': None,
                'item_id': None
            }

            if classification.is_immediate():
                # Process immediately
                self.processed_count += 1
                self.immediate_processed.append(request)
                result['action'] = 'processed_immediately'
                result['message'] = f"✓ Processed at Layer 1 (immediate urgency)"
            else:
                # Defer to Layer 2
                self.deferred_count += 1
                item_id = self.bridge.defer_item(
                    title=f"Layer 1 → 2: {request[:50]}",
                    content=request,
                    classification=classification,
                    triggers=['layer-2-review']
                )
                self.deferred_to_layer2.append({
                    'request': request,
                    'item_id': item_id,
                    'classification': classification
                })
                result['action'] = 'deferred_to_layer_2'
                result['item_id'] = item_id
                result['message'] = f"⏭ Deferred to Layer 2 ({classification.urgency} urgency)"

            return result

        def get_deferred_items(self):
            """Get items deferred to Layer 2"""
            return self.deferred_to_layer2

    # Create the operational agent surface instance
    operational_agent = OperationalAgentSurface()
    return operational_agent, OperationalAgentSurface


@app.cell
def __(mo):
    mo.md("## Interactive Request Processing")
    return


@app.cell
def __(mo):
    # Input form for processing requests
    request_input = mo.ui.text_area(
        label="Enter request to process:",
        placeholder="Example: Fix authentication bug in login service\nExample: Explore potential ML framework upgrades\nExample: Critical production error - server down",
        full_width=True
    )

    process_button = mo.ui.button(
        label="Process Request",
        on_click=lambda: None
    )

    mo.vstack([request_input, process_button])
    return process_button, request_input


@app.cell
def __(operational_agent, process_button, request_input, mo):
    # Process when button is clicked
    result = None
    if process_button.value and request_input.value:
        result = operational_agent.process(request_input.value)

    if result:
        # Display result with color coding
        action_color = "green" if result['action'] == 'processed_immediately' else "blue"

        mo.vstack([
            mo.md(f"### Result: {result['message']}"),
            mo.ui.table({
                'Property': ['Layer', 'Action', 'Value', 'Urgency', 'Authority', 'Confidence'],
                'Value': [
                    result['layer'],
                    result['action'],
                    result['classification']['value'],
                    result['classification']['urgency'],
                    result['classification']['authority'],
                    f"{result['classification']['confidence']:.2f}"
                ]
            }),
            mo.md(f"**Item ID:** `{result.get('item_id', 'N/A')}`") if result.get('item_id') else mo.md("")
        ])
    else:
        mo.md("*Enter a request and click 'Process Request' to see classification and routing*")
    return action_color, result


@app.cell
def __(mo):
    mo.md("## Processing Statistics")
    return


@app.cell
def __(operational_agent, mo):
    stats = operational_agent.get_stats()

    mo.ui.table({
        'Metric': ['Total Processed', 'Total Deferred', 'Processing Rate'],
        'Value': [
            stats['processed'],
            stats['deferred'],
            f"{stats['processed'] / (stats['processed'] + stats['deferred']) * 100:.1f}%"
            if (stats['processed'] + stats['deferred']) > 0 else "0%"
        ]
    })
    return (stats,)


@app.cell
def __(operational_agent, mo):
    mo.md("## Items Deferred to Layer 2")
    return


@app.cell
def __(operational_agent, mo):
    deferred = operational_agent.get_deferred_items()

    if deferred:
        mo.ui.table({
            'Request': [d['request'][:60] + '...' if len(d['request']) > 60 else d['request'] for d in deferred],
            'Item ID': [d['item_id'] for d in deferred],
            'Value': [d['classification'].value for d in deferred],
            'Urgency': [d['classification'].urgency for d in deferred]
        })
    else:
        mo.md("*No items deferred yet*")
    return (deferred,)


@app.cell
def __(mo):
    mo.md("""
    ---

    ## Configuration

    **Layer:** 1 (Operational)
    **Defer Threshold:** Anything not `urgency == immediate`
    **Escalation Target:** Layer 2 (Tactical)
    **Processing Strategy:** Immediate processing only
    """)
    return


@app.cell
def __(mo):
    mo.md("""
    ## API Surface

    This notebook exposes the following agent API:

    ```python
    # Import from another notebook
    from marimo_agents.layers.layer_1_operational import operational_agent

    # Process a request
    result = operational_agent.process("Fix critical bug")

    # Get deferred items for Layer 2 pickup
    items = operational_agent.get_deferred_items()
    ```
    """)
    return


if __name__ == "__main__":
    app.run()
