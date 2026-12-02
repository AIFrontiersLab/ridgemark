"""Ports: the interfaces the application core requires from the outside world.

Adapters under ``continued_pretraining_pipeline.adapters`` implement these protocols. The core never
imports an adapter directly; the composition root (``container.py``) wires them.
"""

from continued_pretraining_pipeline.ports.audit import AuditSink
from continued_pretraining_pipeline.ports.cache import RankingCache
from continued_pretraining_pipeline.ports.corpus import CorpusRepository
from continued_pretraining_pipeline.ports.event_bus import EventBus
from continued_pretraining_pipeline.ports.repository import RunRepository
from continued_pretraining_pipeline.ports.scorer import RelevanceScorer

__all__ = ["AuditSink", "CorpusRepository", "EventBus", "RankingCache", "RelevanceScorer", "RunRepository"]
