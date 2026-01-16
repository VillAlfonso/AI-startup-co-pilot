from pydantic import BaseModel, Field
from typing import List, Literal, Optional


class Finding(BaseModel):
    title: str = Field(..., description="Concrete problem detected")
    evidence: List[str] = Field(..., description="Observable signals")
    implication: str = Field(
        ..., description="Likely impact in the next 3–6 months"
    )
    confidence: float = Field(
        ..., ge=0.0, le=1.0, description="Rule confidence"
    )


class Recommendation(BaseModel):
    action: str
    rationale: str
    effort: Literal["low", "medium", "high"]
    expected_impact: Literal["low", "medium", "high"]


class WebsiteSignals(BaseModel):
    product_type: Literal[
        "b2b_saas", "consumer", "dev_tool", "marketplace", "unknown"
    ]
    target_user: Optional[str]
    messaging_maturity: Literal["early", "mixed", "clear"]
    implied_technical_complexity: Literal["low", "medium", "high"]


class HiringSignals(BaseModel):
    frontend_roles: int
    backend_roles: int
    data_roles: int
    infra_roles: int
    product_roles: int
    notable_patterns: List[str]


class EngineeringJudgment(BaseModel):
    near_term_problems: List[Finding]
    what_to_fix_in_30_days: List[Recommendation]
    where_ai_helps: List[str]
    where_ai_hurts: List[str]
    what_not_to_do_yet: List[str]


class StartupAssessment(BaseModel):
    url: str
    website_signals: WebsiteSignals
    hiring_signals: HiringSignals
    judgment: EngineeringJudgment
    overall_confidence: float = Field(..., ge=0.0, le=1.0)
    notes: Optional[str] = None
