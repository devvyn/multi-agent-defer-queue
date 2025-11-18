"""
Layer 3: Strategic Analyzer Surface
====================================

Top layer of the agent stack - performs cross-temporal analysis and
manages collective intelligence accumulation.

Capabilities:
- Analyze patterns escalated from Layer 2
- Cross-temporal intelligence extraction
- Collective knowledge graph updates
- Strategic insight generation
- Long-term value accumulation
"""

import marimo

__generated_with = "0.9.14"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import sys
    from pathlib import Path
    from datetime import datetime
    from collections import Counter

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

    mo.md("# Layer 3: Strategic Analyzer Surface")
    return mo, DeferQueueBridge, Classification, AgentSurface, DeferredItem, Path, sys, datetime, Counter


@app.cell
def __(mo):
    mo.md("""
    ## Role: Cross-Temporal Intelligence & Strategic Analysis

    This is the **top layer** of the agent stack - focused on long-term patterns.

    **Analysis Flow:**
    1. Receive escalated items from Layer 2
    2. Analyze across entire corpus (active + deferred + activated)
    3. Extract cross-temporal patterns
    4. Generate strategic insights
    5. Update collective intelligence
    6. Produce actionable recommendations
    """)
    return


@app.cell
def __(DeferQueueBridge, AgentSurface, Counter):
    class StrategicAnalyzerSurface(AgentSurface):
        """Layer 3: Strategic analysis and collective intelligence"""

        def __init__(self):
            super().__init__(layer=3, name="Strategic")
            self.strategic_insights = []
            self.cross_temporal_patterns = []
            self.knowledge_graph = {
                'concepts': [],
                'relationships': [],
                'themes': []
            }

        def analyze_corpus(self):
            """Analyze entire corpus for strategic patterns"""
            # Get all deferred items (strategic focus)
            all_items = self.bridge.review_deferred()
            strategic_items = [
                item for item in all_items
                if item.classification.value == 'strategic'
            ]

            analysis = {
                'total_items': len(all_items),
                'strategic_items': len(strategic_items),
                'insights': [],
                'patterns': [],
                'recommendations': []
            }

            # Cross-temporal pattern extraction
            patterns = self._extract_cross_temporal_patterns(all_items)
            analysis['patterns'] = patterns
            self.cross_temporal_patterns.extend(patterns)

            # Generate strategic insights
            insights = self._generate_strategic_insights(strategic_items, patterns)
            analysis['insights'] = insights
            self.strategic_insights.extend(insights)

            # Update knowledge graph
            self._update_knowledge_graph(all_items, patterns, insights)

            # Generate recommendations
            recommendations = self._generate_recommendations(patterns, insights)
            analysis['recommendations'] = recommendations

            self.processed_count += 1

            return analysis

        def _extract_cross_temporal_patterns(self, items):
            """Extract patterns across time"""
            patterns = []

            if not items:
                return patterns

            # Pattern 1: Temporal clustering
            # Group items by time periods
            time_buckets = {'recent': [], 'week': [], 'month': [], 'older': []}

            for item in items:
                age_days = self._calculate_age_days(item.deferred_at)
                if age_days < 1:
                    time_buckets['recent'].append(item)
                elif age_days < 7:
                    time_buckets['week'].append(item)
                elif age_days < 30:
                    time_buckets['month'].append(item)
                else:
                    time_buckets['older'].append(item)

            for period, bucket_items in time_buckets.items():
                if len(bucket_items) >= 2:
                    patterns.append({
                        'type': 'temporal_cluster',
                        'period': period,
                        'count': len(bucket_items),
                        'description': f'{len(bucket_items)} items from {period} period',
                        'significance': 'high' if len(bucket_items) > 5 else 'medium'
                    })

            # Pattern 2: Value evolution
            # Track how value classifications evolve
            value_evolution = Counter([item.classification.value for item in items])

            if value_evolution['strategic'] > value_evolution['operational']:
                patterns.append({
                    'type': 'value_evolution',
                    'trend': 'strategic_focus',
                    'ratio': value_evolution['strategic'] / max(value_evolution['operational'], 1),
                    'description': 'Strong strategic focus detected',
                    'significance': 'high'
                })

            # Pattern 3: Authority patterns
            authority_dist = Counter([item.classification.authority for item in items])
            dominant_authority = authority_dist.most_common(1)[0] if authority_dist else None

            if dominant_authority and dominant_authority[1] >= 3:
                patterns.append({
                    'type': 'authority_pattern',
                    'authority': dominant_authority[0],
                    'count': dominant_authority[1],
                    'description': f'Dominant authority pattern: {dominant_authority[0]}',
                    'significance': 'medium'
                })

            # Pattern 4: Trigger interdependencies
            trigger_network = {}
            for item in items:
                for trigger in item.triggers:
                    if trigger not in trigger_network:
                        trigger_network[trigger] = []
                    trigger_network[trigger].append(item.id)

            for trigger, item_ids in trigger_network.items():
                if len(item_ids) >= 2:
                    patterns.append({
                        'type': 'trigger_interdependency',
                        'trigger': trigger,
                        'affected_items': len(item_ids),
                        'description': f'{len(item_ids)} items dependent on: {trigger}',
                        'significance': 'high' if len(item_ids) > 3 else 'medium'
                    })

            return patterns

        def _generate_strategic_insights(self, strategic_items, patterns):
            """Generate strategic insights from patterns"""
            insights = []

            # Insight 1: Value accumulation rate
            if strategic_items:
                insights.append({
                    'type': 'value_accumulation',
                    'metric': len(strategic_items),
                    'description': f'{len(strategic_items)} strategic items in queue - intelligence accumulating',
                    'action': 'Consider scheduled strategic review sessions'
                })

            # Insight 2: Pattern significance
            high_sig_patterns = [p for p in patterns if p.get('significance') == 'high']
            if high_sig_patterns:
                insights.append({
                    'type': 'pattern_significance',
                    'metric': len(high_sig_patterns),
                    'description': f'{len(high_sig_patterns)} high-significance patterns detected',
                    'action': 'Investigate for framework-level opportunities'
                })

            # Insight 3: Cross-layer intelligence
            trigger_patterns = [p for p in patterns if p['type'] == 'trigger_interdependency']
            if trigger_patterns:
                insights.append({
                    'type': 'cross_layer_intelligence',
                    'metric': len(trigger_patterns),
                    'description': f'{len(trigger_patterns)} trigger networks identified',
                    'action': 'Consider creating workflow automation'
                })

            # Insight 4: Strategic readiness
            if strategic_items and patterns:
                readiness_score = min(100, (len(strategic_items) + len(patterns)) * 10)
                insights.append({
                    'type': 'strategic_readiness',
                    'metric': readiness_score,
                    'description': f'Strategic corpus readiness: {readiness_score}%',
                    'action': 'Ready for knowledge extraction' if readiness_score > 50 else 'Continue accumulation'
                })

            return insights

        def _update_knowledge_graph(self, items, patterns, insights):
            """Update the collective knowledge graph"""
            # Extract concepts from items
            for item in items:
                # Simplified concept extraction (in production, use NLP)
                words = item.title.lower().split()
                for word in words:
                    if len(word) > 5 and word not in self.knowledge_graph['concepts']:
                        self.knowledge_graph['concepts'].append(word)

            # Add pattern-based themes
            for pattern in patterns:
                theme = f"{pattern['type']}:{pattern.get('description', '')[:50]}"
                if theme not in self.knowledge_graph['themes']:
                    self.knowledge_graph['themes'].append(theme)

            # Create relationships from insights
            for insight in insights:
                relationship = {
                    'type': insight['type'],
                    'strength': insight['metric'],
                    'description': insight['description']
                }
                self.knowledge_graph['relationships'].append(relationship)

        def _generate_recommendations(self, patterns, insights):
            """Generate actionable strategic recommendations"""
            recommendations = []

            # Recommendation 1: Based on temporal patterns
            temporal = [p for p in patterns if p['type'] == 'temporal_cluster']
            if temporal:
                recommendations.append({
                    'priority': 'high',
                    'category': 'workflow',
                    'title': 'Optimize Review Cadence',
                    'description': 'Temporal clustering detected - adjust review schedules',
                    'action': 'Configure automated reviews for peak periods'
                })

            # Recommendation 2: Based on value evolution
            value_evo = [p for p in patterns if p['type'] == 'value_evolution']
            if value_evo and value_evo[0].get('trend') == 'strategic_focus':
                recommendations.append({
                    'priority': 'high',
                    'category': 'resource_allocation',
                    'title': 'Increase Strategic Capacity',
                    'description': 'High strategic item ratio detected',
                    'action': 'Allocate more resources to strategic analysis'
                })

            # Recommendation 3: Based on trigger interdependencies
            trigger_deps = [p for p in patterns if p['type'] == 'trigger_interdependency']
            if trigger_deps:
                recommendations.append({
                    'priority': 'medium',
                    'category': 'automation',
                    'title': 'Create Trigger Workflows',
                    'description': f'{len(trigger_deps)} trigger networks identified',
                    'action': 'Implement automated trigger monitoring'
                })

            # Recommendation 4: Based on readiness
            readiness = [i for i in insights if i['type'] == 'strategic_readiness']
            if readiness and readiness[0]['metric'] > 70:
                recommendations.append({
                    'priority': 'high',
                    'category': 'action',
                    'title': 'Execute Strategic Review',
                    'description': 'High strategic readiness detected',
                    'action': 'Schedule strategic planning session'
                })

            return recommendations

        def _calculate_age_days(self, deferred_at_str):
            """Calculate age in days"""
            try:
                if not deferred_at_str:
                    return 0
                deferred_at = datetime.fromisoformat(deferred_at_str.replace('Z', '+00:00'))
                age = datetime.now().astimezone() - deferred_at
                return age.total_seconds() / 86400  # seconds to days
            except:
                return 0

        def get_knowledge_graph(self):
            """Get the current knowledge graph"""
            return {
                'concepts': len(self.knowledge_graph['concepts']),
                'themes': len(self.knowledge_graph['themes']),
                'relationships': len(self.knowledge_graph['relationships']),
                'top_concepts': self.knowledge_graph['concepts'][:10],
                'recent_themes': self.knowledge_graph['themes'][-5:]
            }

    # Create the strategic analyzer surface instance
    strategic_analyzer = StrategicAnalyzerSurface()
    return strategic_analyzer, StrategicAnalyzerSurface


@app.cell
def __(mo):
    mo.md("## Strategic Analysis Controls")
    return


@app.cell
def __(mo):
    analyze_button = mo.ui.button(
        label="Analyze Strategic Corpus",
        on_click=lambda: None
    )

    mo.hstack([analyze_button])
    return (analyze_button,)


@app.cell
def __(strategic_analyzer, analyze_button, mo):
    # Perform analysis when button clicked
    strategic_analysis = None
    if analyze_button.value:
        strategic_analysis = strategic_analyzer.analyze_corpus()

    if strategic_analysis:
        mo.vstack([
            mo.md(f"### Strategic Analysis Complete"),
            mo.ui.table({
                'Metric': [
                    'Total Items Analyzed',
                    'Strategic Items',
                    'Patterns Detected',
                    'Insights Generated',
                    'Recommendations'
                ],
                'Value': [
                    strategic_analysis['total_items'],
                    strategic_analysis['strategic_items'],
                    len(strategic_analysis['patterns']),
                    len(strategic_analysis['insights']),
                    len(strategic_analysis['recommendations'])
                ]
            })
        ])
    else:
        mo.md("*Click 'Analyze Strategic Corpus' to perform cross-temporal analysis*")
    return (strategic_analysis,)


@app.cell
def __(mo):
    mo.md("## Cross-Temporal Patterns")
    return


@app.cell
def __(strategic_analysis, mo):
    if strategic_analysis and strategic_analysis['patterns']:
        pattern_data = strategic_analysis['patterns']
        mo.ui.table({
            'Type': [p['type'] for p in pattern_data],
            'Description': [p['description'] for p in pattern_data],
            'Significance': [p.get('significance', 'medium') for p in pattern_data]
        })
    else:
        mo.md("*No patterns detected yet*")
    return (pattern_data,) if strategic_analysis and strategic_analysis['patterns'] else ()


@app.cell
def __(mo):
    mo.md("## Strategic Insights")
    return


@app.cell
def __(strategic_analysis, mo):
    if strategic_analysis and strategic_analysis['insights']:
        insight_data = strategic_analysis['insights']
        mo.ui.table({
            'Type': [i['type'] for i in insight_data],
            'Metric': [str(i['metric']) for i in insight_data],
            'Description': [i['description'] for i in insight_data],
            'Action': [i['action'] for i in insight_data]
        })
    else:
        mo.md("*No insights generated yet*")
    return (insight_data,) if strategic_analysis and strategic_analysis['insights'] else ()


@app.cell
def __(mo):
    mo.md("## Strategic Recommendations")
    return


@app.cell
def __(strategic_analysis, mo):
    if strategic_analysis and strategic_analysis['recommendations']:
        rec_data = strategic_analysis['recommendations']
        mo.ui.table({
            'Priority': [r['priority'] for r in rec_data],
            'Category': [r['category'] for r in rec_data],
            'Title': [r['title'] for r in rec_data],
            'Description': [r['description'] for r in rec_data],
            'Action': [r['action'] for r in rec_data]
        })
    else:
        mo.md("*No recommendations yet*")
    return (rec_data,) if strategic_analysis and strategic_analysis['recommendations'] else ()


@app.cell
def __(mo):
    mo.md("## Knowledge Graph Status")
    return


@app.cell
def __(strategic_analyzer, mo):
    kg = strategic_analyzer.get_knowledge_graph()

    mo.vstack([
        mo.ui.table({
            'Metric': ['Concepts', 'Themes', 'Relationships'],
            'Count': [kg['concepts'], kg['themes'], kg['relationships']]
        }),
        mo.md("### Recent Themes"),
        mo.md('\n'.join([f"- {theme}" for theme in kg['recent_themes']]) if kg['recent_themes'] else "*No themes yet*")
    ])
    return (kg,)


@app.cell
def __(mo):
    mo.md("## Analyzer Statistics")
    return


@app.cell
def __(strategic_analyzer, mo):
    strat_stats = strategic_analyzer.get_stats()

    mo.ui.table({
        'Metric': [
            'Analyses Performed',
            'Total Insights',
            'Total Patterns',
            'Knowledge Graph Size'
        ],
        'Value': [
            strat_stats['processed'],
            len(strategic_analyzer.strategic_insights),
            len(strategic_analyzer.cross_temporal_patterns),
            len(strategic_analyzer.knowledge_graph['concepts']) +
            len(strategic_analyzer.knowledge_graph['themes']) +
            len(strategic_analyzer.knowledge_graph['relationships'])
        ]
    })
    return (strat_stats,)


@app.cell
def __(mo):
    mo.md("""
    ---

    ## Configuration

    **Layer:** 3 (Strategic)
    **Focus:** Long-term patterns and collective intelligence
    **Analysis Types:**
    - Cross-temporal pattern extraction
    - Value evolution tracking
    - Authority pattern analysis
    - Trigger interdependency mapping

    **Output:**
    - Strategic insights
    - Actionable recommendations
    - Knowledge graph updates
    """)
    return


@app.cell
def __(mo):
    mo.md("""
    ## API Surface

    This notebook exposes the following agent API:

    ```python
    # Import from another notebook
    from marimo_agents.layers.layer_3_strategic import strategic_analyzer

    # Perform strategic analysis
    analysis = strategic_analyzer.analyze_corpus()

    # Get knowledge graph
    kg = strategic_analyzer.get_knowledge_graph()

    # Access insights
    insights = strategic_analyzer.strategic_insights
    ```
    """)
    return


if __name__ == "__main__":
    app.run()
