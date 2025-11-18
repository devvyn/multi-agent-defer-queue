"""
Marimo Agent Stacking - AI Strata Infrastructure

Layered marimo notebooks forming AI strata through agent call surface
stacking implemented as infrastructure as code.
"""

__version__ = "1.0.0"

from .utils.defer_bridge import (
    DeferQueueBridge,
    Classification,
    DeferredItem,
    AgentSurface
)

__all__ = [
    'DeferQueueBridge',
    'Classification',
    'DeferredItem',
    'AgentSurface'
]
