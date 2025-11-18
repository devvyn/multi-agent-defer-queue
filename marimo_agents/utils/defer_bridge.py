"""
Python bridge to the defer queue bash infrastructure.
Provides clean Python APIs for marimo agent notebooks.
"""

import subprocess
import json
import os
from pathlib import Path
from typing import Optional, Dict, List, Any
from datetime import datetime
from dataclasses import dataclass, asdict


# Get repository root
REPO_ROOT = Path(__file__).parent.parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
DEFER_QUEUE_DIR = Path(os.environ.get('DEFER_QUEUE_DIR', REPO_ROOT / 'defer-queue'))


@dataclass
class Classification:
    """Classification metadata for a message/item"""
    value: str  # strategic, tactical, operational
    urgency: str  # immediate, soon, eventual, conditional
    authority: str  # human-only, agent-capable, investigative, collaborative
    confidence: float

    def is_immediate(self) -> bool:
        return self.urgency == "immediate"

    def is_deferred(self) -> bool:
        return self.urgency in ["soon", "eventual", "conditional"]


@dataclass
class DeferredItem:
    """Represents a deferred item in the queue"""
    id: str
    title: str
    content: str
    classification: Classification
    deferred_at: str
    triggers: List[str]
    review_schedule: Dict[str, Any]
    status: str
    metadata_path: Optional[Path] = None
    content_path: Optional[Path] = None

    def to_dict(self) -> Dict:
        return asdict(self)


class DeferQueueBridge:
    """Bridge to defer queue bash scripts"""

    def __init__(self):
        self.scripts_dir = SCRIPTS_DIR
        self.defer_queue_dir = DEFER_QUEUE_DIR

    def classify(self, content: str, sender: str = "agent") -> Classification:
        """
        Classify content using classify-event.sh

        Args:
            content: Text content to classify
            sender: Identifier for the sender

        Returns:
            Classification object
        """
        # Create temporary file for content
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write(content)
            temp_path = f.name

        try:
            result = subprocess.run(
                [str(self.scripts_dir / "classify-event.sh"), temp_path],
                capture_output=True,
                text=True,
                check=False
            )

            # Parse output (format: value|urgency|authority|confidence)
            output = result.stdout.strip()
            if output:
                parts = output.split('|')
                if len(parts) >= 4:
                    return Classification(
                        value=parts[0],
                        urgency=parts[1],
                        authority=parts[2],
                        confidence=float(parts[3])
                    )

            # Default classification if parsing fails
            return Classification(
                value="operational",
                urgency="soon",
                authority="agent-capable",
                confidence=0.5
            )
        finally:
            os.unlink(temp_path)

    def defer_item(self, title: str, content: str,
                   classification: Optional[Classification] = None,
                   triggers: Optional[List[str]] = None) -> str:
        """
        Defer an item to the queue

        Args:
            title: Title of the item
            content: Content to defer
            classification: Optional classification (will auto-classify if None)
            triggers: Optional list of trigger conditions

        Returns:
            Item ID
        """
        # Create temporary file for content
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write(f"# {title}\n\n{content}")
            temp_path = f.name

        try:
            # If no classification, auto-classify
            if classification is None:
                classification = self.classify(content)

            # Build command
            cmd = [
                str(self.scripts_dir / "defer-item.sh"),
                temp_path,
                "--category", classification.value
            ]

            if triggers:
                for trigger in triggers:
                    cmd.extend(["--trigger", trigger])

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=False
            )

            # Extract item ID from output
            output = result.stdout.strip()
            # Look for pattern like "Deferred item: ID"
            for line in output.split('\n'):
                if 'deferred item' in line.lower() or 'id:' in line.lower():
                    # Extract ID (timestamp-deferred-uuid format)
                    parts = line.split()
                    for part in parts:
                        if 'deferred' in part:
                            return part

            # Generate ID if not found
            return f"{datetime.now().strftime('%Y%m%d%H%M%S')}-deferred-agent"
        finally:
            os.unlink(temp_path)

    def review_deferred(self, category: Optional[str] = None,
                       older_than: Optional[str] = None,
                       trigger: Optional[str] = None) -> List[DeferredItem]:
        """
        Review deferred items

        Args:
            category: Filter by category (strategic, tactical, operational)
            older_than: Filter by age (e.g., "7d", "30d")
            trigger: Filter by trigger condition

        Returns:
            List of DeferredItem objects
        """
        cmd = [str(self.scripts_dir / "review-deferred.sh")]

        if category:
            cmd.extend(["--category", category])
        if older_than:
            cmd.extend(["--older-than", older_than])
        if trigger:
            cmd.extend(["--trigger", trigger])

        if not any([category, older_than, trigger]):
            cmd.append("--all")

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False
        )

        # Parse the defer queue directory to get items
        items = []
        if self.defer_queue_dir.exists():
            for category_dir in self.defer_queue_dir.iterdir():
                if category_dir.is_dir() and category_dir.name in ['strategic', 'tactical', 'operational']:
                    for meta_file in category_dir.glob("*.meta.json"):
                        try:
                            with open(meta_file) as f:
                                meta = json.load(f)

                            # Find corresponding content file
                            content_file = meta_file.with_suffix('').with_suffix('.md')
                            content = ""
                            if content_file.exists():
                                with open(content_file) as f:
                                    content = f.read()

                            # Extract title from content
                            title = "Untitled"
                            for line in content.split('\n'):
                                if line.startswith('# '):
                                    title = line[2:].strip()
                                    break

                            classification = Classification(
                                value=meta.get('classification', {}).get('value', 'operational'),
                                urgency=meta.get('classification', {}).get('urgency', 'eventual'),
                                authority=meta.get('classification', {}).get('authority', 'agent-capable'),
                                confidence=meta.get('classification', {}).get('confidence', 0.5)
                            )

                            item = DeferredItem(
                                id=meta.get('id', meta_file.stem),
                                title=title,
                                content=content,
                                classification=classification,
                                deferred_at=meta.get('deferred_at', ''),
                                triggers=meta.get('triggers', []),
                                review_schedule=meta.get('review_schedule', {}),
                                status=meta.get('status', 'deferred'),
                                metadata_path=meta_file,
                                content_path=content_file
                            )
                            items.append(item)
                        except Exception as e:
                            print(f"Error parsing {meta_file}: {e}")
                            continue

        return items

    def activate_item(self, item_id: str, route_to: str = "human") -> bool:
        """
        Activate a deferred item

        Args:
            item_id: ID of the item to activate
            route_to: Where to route the item (human, agent, code)

        Returns:
            Success status
        """
        cmd = [
            str(self.scripts_dir / "activate-deferred.sh"),
            item_id,
            "--route-to", route_to
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False
        )

        return result.returncode == 0

    def get_queue_stats(self) -> Dict[str, Any]:
        """Get statistics about the defer queue"""
        items = self.review_deferred()

        stats = {
            'total': len(items),
            'by_category': {
                'strategic': 0,
                'tactical': 0,
                'operational': 0
            },
            'by_urgency': {
                'immediate': 0,
                'soon': 0,
                'eventual': 0,
                'conditional': 0
            },
            'by_authority': {
                'human-only': 0,
                'agent-capable': 0,
                'investigative': 0,
                'collaborative': 0
            }
        }

        for item in items:
            stats['by_category'][item.classification.value] += 1
            stats['by_urgency'][item.classification.urgency] += 1
            stats['by_authority'][item.classification.authority] += 1

        return stats


class AgentSurface:
    """Base class for agent surfaces at different strata"""

    def __init__(self, layer: int, name: str):
        self.layer = layer
        self.name = name
        self.bridge = DeferQueueBridge()
        self.processed_count = 0
        self.deferred_count = 0

    def process(self, request: str, context: Optional[Dict] = None) -> Dict[str, Any]:
        """Process a request - to be overridden by subclasses"""
        raise NotImplementedError

    def should_defer(self, classification: Classification) -> bool:
        """Determine if an item should be deferred"""
        return classification.is_deferred()

    def get_stats(self) -> Dict[str, Any]:
        """Get processing statistics for this agent surface"""
        return {
            'layer': self.layer,
            'name': self.name,
            'processed': self.processed_count,
            'deferred': self.deferred_count
        }
