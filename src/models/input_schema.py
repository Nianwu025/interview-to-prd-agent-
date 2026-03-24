from pydantic import BaseModel, Field


class ProductContext(BaseModel):
    product_name: str = Field(description="Product or project name")
    product_context: str = Field(description="Brief product description and current status")
    target_user: str = Field(description="Target user persona")
    business_goal: str = Field(description="Current business objective")
    focus_area: str = Field(default="", description="Specific area to focus on (optional)")
    constraints: str = Field(default="", description="Known constraints (tech, time, budget)")
    language: str = Field(default="zh-CN", description="Output language: zh-CN or en")


class AgentInput(BaseModel):
    context: ProductContext
    transcript: str = Field(description="User interview transcript text")
