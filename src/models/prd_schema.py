from pydantic import BaseModel, Field


class Requirement(BaseModel):
    id: str = Field(description="Requirement ID like R1, R2, ...")
    description: str = Field(description="Specific, verifiable requirement statement")
    priority: str = Field(description="P0 (must-have) / P1 (should-have) / P2 (nice-to-have)")


class SuccessMetric(BaseModel):
    metric: str = Field(description="Metric name")
    target: str = Field(description="Measurable target value")
    measurement: str = Field(description="How to measure this metric")


class Risk(BaseModel):
    description: str = Field(description="Risk description")
    mitigation: str = Field(description="Suggested mitigation")


class PRDDocument(BaseModel):
    feature_title: str = Field(description="Feature name")
    problem_statement: str = Field(description="What problem, who has it, why it matters")
    interview_evidence: list[str] = Field(description="2-4 supporting quotes with context")
    target_user_scenario: str = Field(description="Target user persona and usage scenario")
    proposed_solution: str = Field(description="Core mechanism and key interactions")
    scope_in: list[str] = Field(description="What this feature includes")
    scope_out: list[str] = Field(description="What this feature explicitly excludes")
    requirements: list[Requirement] = Field(description="3-7 specific requirements")
    success_metrics: list[SuccessMetric] = Field(description="1 primary + 1-2 secondary metrics")
    risks: list[Risk] = Field(description="Real risks and open questions")
