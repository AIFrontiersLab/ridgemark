"""Token Budget Governor.

Enforces per-request and global token ceilings before evidence reaches the answer stage.
"""

from continued_pretraining_pipeline.components.token_budget_governor.adapter import ROLE, build
from continued_pretraining_pipeline.components.token_budget_governor.config import CONFIG, TokenBudgetGovernorConfig
from continued_pretraining_pipeline.components.token_budget_governor.errors import TokenBudgetGovernorError
from continued_pretraining_pipeline.components.token_budget_governor.service import TokenBudgetGovernorService

__all__ = ["CONFIG", "ROLE", "build", "TokenBudgetGovernorConfig", "TokenBudgetGovernorError", "TokenBudgetGovernorService"]
