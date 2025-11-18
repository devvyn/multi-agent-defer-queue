"""
Multi-Agent Stack Monitoring Dashboard
=======================================

Unified view of all three agent layers showing the complete
agent strata architecture in action.

Features:
- Real-time stack status
- Inter-layer communication flow
- Queue statistics
- Performance metrics
- System health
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

    from marimo_agents.utils.defer_bridge import DeferQueueBridge

    mo.md("# 🎛️ Multi-Agent Stack Dashboard")
    return mo, DeferQueueBridge, Path, sys


@app.cell
def __(mo):
    mo.md("""
    ## Architecture Overview

    ```
    ┌─────────────────────────────────────────────┐
    │  Layer 3: Strategic Analyzer                │
    │  • Cross-temporal analysis                  │
    │  • Collective intelligence                  │
    │  • Knowledge graph                          │
    └─────────────────────────────────────────────┘
                      ↑ escalation
    ┌─────────────────────────────────────────────┐
    │  Layer 2: Tactical Coordinator              │
    │  • Pattern detection                        │
    │  • Timing evaluation                        │
    │  • Queue management                         │
    └─────────────────────────────────────────────┘
                      ↑ deferral
    ┌─────────────────────────────────────────────┐
    │  Layer 1: Operational Agent                 │
    │  • Classification                           │
    │  • Immediate processing                     │
    │  • Routing decisions                        │
    └─────────────────────────────────────────────┘
                      ↑ requests
                    Users
    ```
    """)
    return


@app.cell
def __(mo):
    mo.md("## System Status")
    return


@app.cell
def __(DeferQueueBridge, mo):
    bridge = DeferQueueBridge()
    stats = bridge.get_queue_stats()

    mo.callout(
        mo.vstack([
            mo.md(f"### Defer Queue Statistics"),
            mo.ui.table({
                'Metric': ['Total Items', 'Strategic', 'Tactical', 'Operational'],
                'Count': [
                    stats['total'],
                    stats['by_category']['strategic'],
                    stats['by_category']['tactical'],
                    stats['by_category']['operational']
                ]
            })
        ]),
        kind='info'
    )
    return bridge, stats


@app.cell
def __(mo):
    mo.md("## Distribution by Category")
    return


@app.cell
def __(stats, mo):
    # Create a simple visualization of category distribution
    categories = stats['by_category']

    if stats['total'] > 0:
        mo.ui.table({
            'Category': list(categories.keys()),
            'Count': list(categories.values()),
            'Percentage': [
                f"{(count / stats['total'] * 100):.1f}%"
                for count in categories.values()
            ]
        })
    else:
        mo.md("*No items in queue*")
    return (categories,)


@app.cell
def __(mo):
    mo.md("## Distribution by Urgency")
    return


@app.cell
def __(stats, mo):
    urgency_dist = stats['by_urgency']

    if stats['total'] > 0:
        mo.ui.table({
            'Urgency': list(urgency_dist.keys()),
            'Count': list(urgency_dist.values()),
            'Percentage': [
                f"{(count / stats['total'] * 100):.1f}%"
                for count in urgency_dist.values()
            ]
        })
    else:
        mo.md("*No items in queue*")
    return (urgency_dist,)


@app.cell
def __(mo):
    mo.md("## Distribution by Authority")
    return


@app.cell
def __(stats, mo):
    authority_dist = stats['by_authority']

    if stats['total'] > 0:
        mo.ui.table({
            'Authority': list(authority_dist.keys()),
            'Count': list(authority_dist.values()),
            'Percentage': [
                f"{(count / stats['total'] * 100):.1f}%"
                for count in authority_dist.values()
            ]
        })
    else:
        mo.md("*No items in queue*")
    return (authority_dist,)


@app.cell
def __(mo):
    mo.md("## Recent Items in Queue")
    return


@app.cell
def __(bridge, mo):
    all_items = bridge.review_deferred()

    if all_items:
        # Show most recent 10 items
        recent_items = sorted(
            all_items,
            key=lambda x: x.deferred_at if x.deferred_at else '',
            reverse=True
        )[:10]

        mo.ui.table({
            'Title': [item.title[:60] for item in recent_items],
            'Category': [item.classification.value for item in recent_items],
            'Urgency': [item.classification.urgency for item in recent_items],
            'Authority': [item.classification.authority for item in recent_items],
            'Confidence': [f"{item.classification.confidence:.2f}" for item in recent_items]
        })
    else:
        mo.md("*No items in queue*")
    return all_items, recent_items


@app.cell
def __(mo):
    mo.md("## Layer Health Indicators")
    return


@app.cell
def __(stats, mo):
    # Health indicators based on queue state
    health = {
        'layer_1': '🟢 Healthy',
        'layer_2': '🟢 Healthy',
        'layer_3': '🟢 Healthy',
        'overall': '🟢 All Systems Operational'
    }

    # Check for potential issues
    if stats['total'] > 50:
        health['layer_2'] = '🟡 High Queue Volume'
        health['overall'] = '🟡 Review Recommended'

    if stats['by_category']['strategic'] > 10:
        health['layer_3'] = '🟡 Strategic Backlog'
        health['overall'] = '🟡 Strategic Review Needed'

    if stats['total'] > 100:
        health['overall'] = '🔴 Critical - Queue Overflow'

    mo.ui.table({
        'Component': ['Layer 1: Operational', 'Layer 2: Tactical', 'Layer 3: Strategic', 'Overall System'],
        'Status': [health['layer_1'], health['layer_2'], health['layer_3'], health['overall']]
    })
    return (health,)


@app.cell
def __(mo):
    mo.md("## Quick Actions")
    return


@app.cell
def __(mo):
    refresh_button = mo.ui.button(label="🔄 Refresh Dashboard")
    review_strategic = mo.ui.button(label="🎯 Review Strategic Items")
    review_tactical = mo.ui.button(label="⚙️ Review Tactical Items")
    analyze_patterns = mo.ui.button(label="📊 Analyze Patterns")

    mo.hstack([refresh_button, review_strategic, review_tactical, analyze_patterns])
    return analyze_patterns, refresh_button, review_strategic, review_tactical


@app.cell
def __(mo):
    mo.md("""
    ---

    ## Infrastructure as Code

    This dashboard is **infrastructure as code** - the marimo notebook itself
    defines the monitoring and control surface for the entire agent stack.

    **Key Features:**
    - Reactive updates (powered by marimo's reactive runtime)
    - Real-time metrics
    - Interactive controls
    - Composable with other layers

    **Architecture:**
    - Each layer is a separate marimo notebook
    - Layers communicate via the defer queue
    - Dashboard monitors all layers simultaneously
    - Everything is version-controlled Python code
    """)
    return


@app.cell
def __(mo):
    mo.md("""
    ## System Architecture: Infrastructure as Code

    Each component is defined declaratively in marimo notebooks:

    | Component | Notebook | API Surface |
    |-----------|----------|-------------|
    | Layer 1   | `layer_1_operational.py` | `operational_agent.process()` |
    | Layer 2   | `layer_2_tactical.py` | `tactical_coordinator.review_queue()` |
    | Layer 3   | `layer_3_strategic.py` | `strategic_analyzer.analyze_corpus()` |
    | Dashboard | `dashboard.py` | Monitoring & control |

    **Benefits:**
    - ✅ Version controlled infrastructure
    - ✅ Reproducible agent stacks
    - ✅ Visual debugging and monitoring
    - ✅ Interactive development
    - ✅ Composable architecture
    """)
    return


if __name__ == "__main__":
    app.run()
