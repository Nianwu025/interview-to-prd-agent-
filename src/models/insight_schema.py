from pydantic import BaseModel, Field


class PainPoint(BaseModel):
    description: str = Field(description="Clear description of the pain point")
    severity: str = Field(description="high / medium / low")
    quotes: list[str] = Field(description="1-2 supporting quotes from the transcript")


class UserGoal(BaseModel):
    description: str = Field(description="What the user is trying to achieve")
    context: str = Field(description="Why this goal matters to them")


class InterviewInsights(BaseModel):
    pain_points: list[PainPoint] = Field(description="Extracted pain points with evidence")
    user_goals: list[UserGoal] = Field(description="User's desired outcomes")
    current_workarounds: list[str] = Field(description="How the user currently handles the problem")
    unmet_needs: list[str] = Field(description="Needs expressed or implied but not met")
    key_quotes: list[str] = Field(description="3-5 most insightful quotes")
    summary: str = Field(description="2-3 sentence synthesis of the interview")
