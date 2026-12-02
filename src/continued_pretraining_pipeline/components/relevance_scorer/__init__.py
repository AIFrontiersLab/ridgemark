"""Relevance Scorer.

Scores query-candidate relevance with a deterministic BM25-style reference model.
"""

from continued_pretraining_pipeline.components.relevance_scorer.adapter import ROLE, build
from continued_pretraining_pipeline.components.relevance_scorer.config import CONFIG, RelevanceScorerConfig
from continued_pretraining_pipeline.components.relevance_scorer.errors import RelevanceScorerError
from continued_pretraining_pipeline.components.relevance_scorer.service import RelevanceScorerService

__all__ = ["CONFIG", "ROLE", "build", "RelevanceScorerConfig", "RelevanceScorerError", "RelevanceScorerService"]
