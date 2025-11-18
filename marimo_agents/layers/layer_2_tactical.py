"""
Layer 2: Tactical Coordinator Surface
======================================

Middle layer of the agent stack - coordinates timing, detects patterns,
and manages the defer queue.

Capabilities:
- Review deferred items from Layer 1
- Pattern detection across deferred items
- Timing evaluation for activation
- Escalation to Layer 3 for strategic analysis
- Re-routing to Layer 1 for immediate processing
"""

import marimo

__generated_with = "0.9.14"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import sys
    from pathlib import Path
    from datetime import datetime, timedelta

    # Add parent directory to path for imports
    repo_root = Path.cwd()
    if repo_root.name == "layers":
        repo_root = repo_root.parent.parent
    sys.path.insert(0, str(repo_root))

    from marimo_agents.utils.defer_bridge import (
        DeferQueueBridge,
        Classification,
        AgentSurface,
        DeferredItem
    )

    mo.md("# Layer 2: Tactical Coordinator Surface")
    return mo, DeferQueueBridge, Classification, AgentSurface, DeferredItem, Path, sys, datetime, timedelta


@app.cell
def __(mo):
    mo.md("""
    ## Role: Timing Coordination & Pattern Detection

    This layer sits **between operational and strategic** layers.

    **Decision Flow:**
    1. Review items deferred from Layer 1
    2. Detect patterns across deferred items
    3. Evaluate timing for activation
    4. Route decisions:
       - **Tactical** items ready → Activate (route to Layer 1 or human)
       - **Strategic** patterns → Escalate to Layer 3
       - **Not ready** → Keep in defer queue
    """)
    return


@app.cell
def __(DeferQueueBridge, AgentSurface):
    class TacticalCoordinatorSurface(AgentSurface):
        """Layer 2: Tactical coordination with pattern detection"""

        def __init__(self):
            super().__init__(layer=2, name="Tactical")
            self.activated_items = []
            self.escalated_to_layer3 = []
            self.patterns_detected = []

        def review_queue(self, category=None):
            """Review deferred queue and make decisions"""
            items = self.bridge.review_deferred(category=category)

            review_results = {
                'total_items': len(items),
                'ready_to_activate': [],
                'escalate_to_strategic': [],
                'keep_deferred': [],
                'patterns': []
            }

            # Analyze each item
            for item in items:
                age_hours = self._calculate_age_hours(item.deferred_at)

                # Decision logic
                if self._should_activate(item, age_hours):
                    review_results['ready_to_activate'].append({
                        'item': item,
                        'reason': f'Age: {age_hours:.1f}h, Value: {item.classification.value}'
                    })
                elif self._should_escalate_to_strategic(item):
                    review_results['escalate_to_strategic'].append({
                        'item': item,
                        'reason': f'Strategic value detected'
                    })
                else:
                    review_results['keep_deferred'].append({
                        'item': item,
                        'reason': f'Not ready (age: {age_hours:.1f}h)'
                    })

            # Pattern detection
            patterns = self._detect_patterns(items)
            review_results['patterns'] = patterns
            self.patterns_detected.extend(patterns)

            return review_results

        def activate_item(self, item_id: str, route_to: str = "human"):
            """Activate a deferred item"""
            success = self.bridge.activate_item(item_id, route_to)
            if success:
                self.activated_items.append({
                    'item_id': item_id,
                    'route_to': route_to,
                    'activated_at': datetime.now().isoformat()
                })
                self.processed_count += 1
            return success

        def escalate_to_strategic(self, items):
            """Escalate items/patterns to Layer 3"""
            for item in items:
                self.escalated_to_layer3.append({
                    'item_id': item['item'].id if hasattr(item, 'get') else item.id,
                    'reason': item.get('reason', 'Pattern detected'),
                    'escalated_at': datetime.now().isoformat()
                })
                self.deferred_count += 1

        def _calculate_age_hours(self, deferred_at_str):
            """Calculate age of item in hours"""
            try:
                if not deferred_at_str:
                    return 0
                deferred_at = datetime.fromisoformat(deferred_at_str.replace('Z', '+00:00'))
                age = datetime.now().astimezone() - deferred_at
                return age.total_seconds() / 3600
            except:
                return 0

        def _should_activate(self, item, age_hours):
            """Determine if item should be activated"""
            # Tactical items older than 24 hours
            if item.classification.value == 'tactical' and age_hours > 24:
                return True
            # Operational items older than 1 hour
            if item.classification.value == 'operational' and age_hours > 1:
                return True
            # Items with triggers (simplified check)
            if item.triggers and age_hours > 0.5:
                return True
            return False

        def _should_escalate_to_strategic(self, item):
            """Determine if item should escalate to Layer 3"""
            # Strategic items always escalate
            if item.classification.value == 'strategic':
                return True
            # High confidence tactical items
            if item.classification.value == 'tactical' and item.classification.confidence > 0.85:
                return True
            return False

        def _detect_patterns(self, items):
            """Detect patterns across deferred items"""
            patterns = []

            # Pattern 1: Multiple items with same value category
            value_counts = {}
            for item in items:
                val = item.classification.value
                value_counts[val] = value_counts.get(val, 0) + 1

            for value, count in value_counts.items():
                if count >= 3:
                    patterns.append({
                        'type': 'category_cluster',
                        'category': value,
                        'count': count,
                        'description': f'{count} items in {value} category - potential theme'
                    })

            # Pattern 2: Common trigger conditions
            trigger_counts = {}
            for item in items:
                for trigger in item.triggers:
                    trigger_counts[trigger] = trigger_counts.get(trigger, 0) + 1

            for trigger, count in trigger_counts.items():
                if count >= 2:
                    patterns.append({
                        'type': 'common_trigger',
                        'trigger': trigger,
                        'count': count,
                        'description': f'{count} items waiting on trigger: {trigger}'
                    })

            # Pattern 3: Authority patterns
            authority_counts = {}
            for item in items:
                auth = item.classification.authority
                authority_counts[auth] = authority_counts.get(auth, 0) + 1

            for authority, count in authority_counts.items():
                if count >= 3:
                    patterns.append({
                        'type': 'authority_cluster',
                        'authority': authority,
                        'count': count,
                        'description': f'{count} items require {authority} authority'
                    })

            return patterns

    # Create the tactical coordinator surface instance
    tactical_coordinator = TacticalCoordinatorSurface()
    return tactical_coordinator, TacticalCoordinatorSurface


@app.cell
def __(mo):
    mo.md("## Queue Review Controls")
    return


@app.cell
def __(mo):
    # Category filter
    category_select = mo.ui.dropdown(
        options=['all', 'strategic', 'tactical', 'operational'],
        value='all',
        label='Filter by category:'
    )

    review_button = mo.ui.button(
        label="Review Defer Queue",
        on_click=lambda: None
    )

    mo.hstack([category_select, review_button])
    return category_select, review_button


@app.cell
def __(tactical_coordinator, category_select, review_button, mo):
    # Perform review when button clicked
    review_results = None
    if review_button.value:
        cat = None if category_select.value == 'all' else category_select.value
        review_results = tactical_coordinator.review_queue(category=cat)

    if review_results:
        mo.vstack([
            mo.md(f"### Review Results: {review_results['total_items']} items analyzed"),
            mo.ui.table({
                'Category': [
                    'Ready to Activate',
                    'Escalate to Strategic',
                    'Keep Deferred',
                    'Patterns Detected'
                ],
                'Count': [
                    len(review_results['ready_to_activate']),
                    len(review_results['escalate_to_strategic']),
                    len(review_results['keep_deferred']),
                    len(review_results['patterns'])
                ]
            })
        ])
    else:
        mo.md("*Click 'Review Defer Queue' to analyze deferred items*")
    return cat, review_results


@app.cell
def __(mo):
    mo.md("## Items Ready to Activate")
    return


@app.cell
def __(review_results, mo):
    if review_results and review_results['ready_to_activate']:
        ready_items = review_results['ready_to_activate']
        mo.ui.table({
            'Title': [item['item'].title[:50] for item in ready_items],
            'Item ID': [item['item'].id for item in ready_items],
            'Value': [item['item'].classification.value for item in ready_items],
            'Reason': [item['reason'] for item in ready_items]
        })
    else:
        mo.md("*No items ready to activate*")
    return (ready_items,) if review_results and review_results['ready_to_activate'] else ()


@app.cell
def __(mo):
    mo.md("## Items to Escalate to Layer 3 (Strategic)")
    return


@app.cell
def __(review_results, mo):
    if review_results and review_results['escalate_to_strategic']:
        strategic_items = review_results['escalate_to_strategic']
        mo.ui.table({
            'Title': [item['item'].title[:50] for item in strategic_items],
            'Item ID': [item['item'].id for item in strategic_items],
            'Confidence': [f"{item['item'].classification.confidence:.2f}" for item in strategic_items],
            'Reason': [item['reason'] for item in strategic_items]
        })
    else:
        mo.md("*No items to escalate to strategic layer*")
    return (strategic_items,) if review_results and review_results['escalate_to_strategic'] else ()


@app.cell
def __(mo):
    mo.md("## Pattern Detection Results")
    return


@app.cell
def __(review_results, mo):
    if review_results and review_results['patterns']:
        patterns = review_results['patterns']
        mo.ui.table({
            'Pattern Type': [p['type'] for p in patterns],
            'Count': [p['count'] for p in patterns],
            'Description': [p['description'] for p in patterns]
        })
    else:
        mo.md("*No patterns detected*")
    return (patterns,) if review_results and review_results['patterns'] else ()


@app.cell
def __(mo):
    mo.md("## Coordinator Statistics")
    return


@app.cell
def __(tactical_coordinator, mo):
    coord_stats = tactical_coordinator.get_stats()

    mo.ui.table({
        'Metric': [
            'Items Activated',
            'Items Escalated to Layer 3',
            'Patterns Detected',
            'Total Decisions'
        ],
        'Value': [
            len(tactical_coordinator.activated_items),
            len(tactical_coordinator.escalated_to_layer3),
            len(tactical_coordinator.patterns_detected),
            coord_stats['processed'] + coord_stats['deferred']
        ]
    })
    return (coord_stats,)


@app.cell
def __(mo):
    mo.md("""
    ---

    ## Configuration

    **Layer:** 2 (Tactical)
    **Activation Criteria:**
    - Tactical items > 24 hours old
    - Operational items > 1 hour old
    - Items with triggers > 30 minutes old

    **Escalation Criteria:**
    - All strategic items
    - High confidence tactical items (>0.85)

    **Pattern Detection:**
    - Category clustering (≥3 items)
    - Common triggers (≥2 items)
    - Authority patterns (≥3 items)
    """)
    return


@app.cell
def __(mo):
    mo.md("""
    ## API Surface

    This notebook exposes the following agent API:

    ```python
    # Import from another notebook
    from marimo_agents.layers.layer_2_tactical import tactical_coordinator

    # Review the defer queue
    results = tactical_coordinator.review_queue(category='tactical')

    # Activate an item
    tactical_coordinator.activate_item('item-id-123', route_to='human')

    # Escalate to Layer 3
    tactical_coordinator.escalate_to_strategic(results['escalate_to_strategic'])
    ```
    """)
    return


if __name__ == "__main__":
    app.run()
