"""Extension points: stage factories and lifecycle hooks."""

from continued_pretraining_pipeline.plugins.hooks import HookManager
from continued_pretraining_pipeline.plugins.registry import StageRegistry

__all__ = ["HookManager", "StageRegistry"]
