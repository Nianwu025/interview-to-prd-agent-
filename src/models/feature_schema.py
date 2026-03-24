from pydantic import BaseModel, Field


class FeatureCandidate(BaseModel):
    name: str = Field(description="Concise feature name")
    problem_solved: str = Field(description="Which pain point(s) it addresses")
    mechanism: str = Field(description="How it works in 2-3 sentences")
    expected_impact: str = Field(description="Which business goal it serves")
    evidence: list[str] = Field(description="Supporting interview quotes")
    effort: str = Field(description="low / medium / high")


class FeatureRecommendations(BaseModel):
    candidates: list[FeatureCandidate] = Field(
        description="Exactly 3 candidate features, ordered from conservative to ambitious"
    )
    reasoning: str = Field(description="Why these 3 were chosen over other possibilities")
