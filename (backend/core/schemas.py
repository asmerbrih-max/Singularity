from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Literal
from pydantic import BaseModel, Field


class DistillationStrategy(str, Enum):
    OUTCOME_DELTA = "outcome_delta"      # تقطير بالمقارنة بين المتوقع والفعلي
    GUARDRAIL = "guardrail"              # تقطير بالحدود والقيود الوقائية
    CONSOLIDATION = "consolidation"      # دمج وتنقية القواعد المتقاربة
    CONTEXT_SCOPED = "context_scoped"    # تقطير مقيد بسياق أو وكيل محدد


class RuleStatus(str, Enum):
    CANDIDATE = "candidate"              # قاعدة مرشحة وتحتاج تأكيداً إضافياً
    ACTIVE = "active"                    # قاعدة نشطة ومعتمدة
    FROZEN = "frozen"                    # قاعدة مجمّدة مؤقتاً
    ARCHIVED = "archived"                # قاعدة مؤرشفة


class DecisionOption(BaseModel):
    option_id: str
    title: str
    risk_score: float = Field(ge=0.0, le=1.0)
    expected_impact: str
    rejected_reason: str | None = None


class DecisionRecord(BaseModel):
    decision_id: str
    context: str = Field(min_length=2)
    agent_scope: str = Field(default="AG1-AG7")
    options: list[DecisionOption] = Field(default_factory=list)
    chosen_option_id: str
    rationale: str = Field(min_length=2)
    expected_outcome: str = Field(min_length=2)
    actual_outcome: str | None = None
    evidence_note: str | None = None
    score: float | None = Field(default=None, ge=0.0, le=1.0)
    status: Literal["pending", "evaluated"] = "pending"
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    evaluated_at: str | None = None


class DistilledRule(BaseModel):
    rule_id: str
    statement: str = Field(min_length=4)
    context: str = Field(min_length=2)
    agent_scope: str = Field(default="AG3")
    strategy: DistillationStrategy
    confidence: float = Field(ge=0.0, le=1.0)
    evidence_count: int = Field(default=1, ge=1)
    source_decision_ids: list[str] = Field(default_factory=list)
    status: RuleStatus = RuleStatus.CANDIDATE
    updated_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
