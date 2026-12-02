"""Role implementations. Components specialise one of these strategies."""

from continued_pretraining_pipeline.stages.answer import AnswerStage
from continued_pretraining_pipeline.stages.approval import ApprovalStage
from continued_pretraining_pipeline.stages.audit import AuditStage
from continued_pretraining_pipeline.stages.base import Stage, StageServices
from continued_pretraining_pipeline.stages.budget import BudgetStage
from continued_pretraining_pipeline.stages.cache import CacheStage
from continued_pretraining_pipeline.stages.enrich import EnrichStage
from continued_pretraining_pipeline.stages.fallback import FallbackStage
from continued_pretraining_pipeline.stages.ingest import IngestStage
from continued_pretraining_pipeline.stages.policy import PolicyStage
from continued_pretraining_pipeline.stages.retrieve import RetrieveStage
from continued_pretraining_pipeline.stages.score import ScoreStage

ROLE_CLASSES: dict[str, type[Stage]] = {
    "ingest": IngestStage,
    "retrieve": RetrieveStage,
    "enrich": EnrichStage,
    "score": ScoreStage,
    "cache": CacheStage,
    "policy": PolicyStage,
    "budget": BudgetStage,
    "approval": ApprovalStage,
    "fallback": FallbackStage,
    "audit": AuditStage,
    "answer": AnswerStage,
}

__all__ = ["ROLE_CLASSES", "Stage", "StageServices", *[cls.__name__ for cls in ROLE_CLASSES.values()]]
