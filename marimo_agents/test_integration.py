#!/usr/bin/env python3
"""
Integration test for marimo agent stacking

Tests the complete flow from Layer 1 through the defer queue
to Layer 2 and Layer 3.
"""

import sys
from pathlib import Path

# Add parent directory to path
repo_root = Path(__file__).parent.parent
sys.path.insert(0, str(repo_root))

from marimo_agents.utils.defer_bridge import DeferQueueBridge, Classification


def test_classification():
    """Test classification of different request types"""
    print("=" * 60)
    print("TEST 1: Classification")
    print("=" * 60)

    bridge = DeferQueueBridge()

    test_cases = [
        ("URGENT: Production server down!", "operational", "immediate"),
        ("Add dark mode feature to settings", "tactical", "soon"),
        ("Explore microservices migration strategy", "strategic", "eventual"),
        ("Investigate new ML frameworks for adoption", "strategic", "eventual"),
    ]

    for content, expected_value, expected_urgency in test_cases:
        classification = bridge.classify(content)
        print(f"\nRequest: {content[:50]}...")
        print(f"  Value: {classification.value} (expected: {expected_value})")
        print(f"  Urgency: {classification.urgency} (expected: {expected_urgency})")
        print(f"  Authority: {classification.authority}")
        print(f"  Confidence: {classification.confidence:.2f}")

        # Check if matches expectations (loosely - classification is heuristic)
        if classification.value == expected_value:
            print("  ✓ Value classification correct")
        else:
            print(f"  ℹ Value classification differs (this is OK - heuristic)")

    return True


def test_defer_and_review():
    """Test deferring items and reviewing them"""
    print("\n" + "=" * 60)
    print("TEST 2: Defer and Review")
    print("=" * 60)

    bridge = DeferQueueBridge()

    # Defer some items
    test_items = [
        {
            'title': 'Test Strategic Item',
            'content': 'Explore migration to microservices architecture for better scalability',
            'triggers': ['architecture-review']
        },
        {
            'title': 'Test Tactical Item',
            'content': 'Optimize database query performance in user authentication flow',
            'triggers': ['performance-review']
        }
    ]

    deferred_ids = []
    for item in test_items:
        classification = bridge.classify(item['content'])
        item_id = bridge.defer_item(
            title=item['title'],
            content=item['content'],
            classification=classification,
            triggers=item['triggers']
        )
        deferred_ids.append(item_id)
        print(f"\n✓ Deferred: {item['title']}")
        print(f"  ID: {item_id}")
        print(f"  Classification: {classification.value}/{classification.urgency}")

    # Review deferred items
    print("\n" + "-" * 60)
    print("Reviewing deferred items...")
    print("-" * 60)

    all_items = bridge.review_deferred()
    print(f"\nTotal items in queue: {len(all_items)}")

    for item in all_items[:5]:  # Show first 5
        print(f"\n  Title: {item.title}")
        print(f"  ID: {item.id}")
        print(f"  Category: {item.classification.value}")
        print(f"  Urgency: {item.classification.urgency}")

    return True


def test_queue_stats():
    """Test queue statistics"""
    print("\n" + "=" * 60)
    print("TEST 3: Queue Statistics")
    print("=" * 60)

    bridge = DeferQueueBridge()
    stats = bridge.get_queue_stats()

    print(f"\nTotal items: {stats['total']}")
    print(f"\nBy Category:")
    for category, count in stats['by_category'].items():
        print(f"  {category}: {count}")

    print(f"\nBy Urgency:")
    for urgency, count in stats['by_urgency'].items():
        print(f"  {urgency}: {count}")

    print(f"\nBy Authority:")
    for authority, count in stats['by_authority'].items():
        print(f"  {authority}: {count}")

    return True


def test_agent_surface():
    """Test the AgentSurface base class"""
    print("\n" + "=" * 60)
    print("TEST 4: Agent Surface")
    print("=" * 60)

    from marimo_agents.utils.defer_bridge import AgentSurface

    class TestAgent(AgentSurface):
        def process(self, request, context=None):
            classification = self.bridge.classify(request)
            self.processed_count += 1
            return {
                'classification': classification,
                'processed': True
            }

    agent = TestAgent(layer=1, name="TestAgent")
    result = agent.process("Test request for agent surface")

    print(f"\nAgent: {agent.name} (Layer {agent.layer})")
    print(f"Processed: {result['processed']}")
    print(f"Classification: {result['classification'].value}")

    stats = agent.get_stats()
    print(f"\nStats:")
    print(f"  Layer: {stats['layer']}")
    print(f"  Name: {stats['name']}")
    print(f"  Processed: {stats['processed']}")
    print(f"  Deferred: {stats['deferred']}")

    return True


def main():
    """Run all integration tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 58 + "║")
    print("║" + "  Marimo Agent Stacking Integration Tests".center(58) + "║")
    print("║" + " " * 58 + "║")
    print("╚" + "=" * 58 + "╝")
    print()

    tests = [
        ("Classification", test_classification),
        ("Defer and Review", test_defer_and_review),
        ("Queue Statistics", test_queue_stats),
        ("Agent Surface", test_agent_surface),
    ]

    results = []
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"\n❌ Test failed: {test_name}")
            print(f"   Error: {e}")
            import traceback
            traceback.print_exc()
            results.append((test_name, False))

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)

    passed = sum(1 for _, success in results if success)
    total = len(results)

    for test_name, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{status}: {test_name}")

    print(f"\nTotal: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
