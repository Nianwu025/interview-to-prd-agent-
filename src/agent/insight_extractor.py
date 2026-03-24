from src.models.input_schema import ProductContext
from src.models.insight_schema import InterviewInsights
from src.prompts import insight_prompt
from src.utils.llm_client import call_llm


def extract_insights(context: ProductContext, transcript: str) -> InterviewInsights:
    """Step 1: Extract structured insights from an interview transcript."""
    user_msg = insight_prompt.USER.format(
        product_name=context.product_name,
        product_context=context.product_context,
        target_user=context.target_user,
        business_goal=context.business_goal,
        focus_area=context.focus_area or "General",
        transcript=transcript,
    )

    return call_llm(
        system_prompt=insight_prompt.SYSTEM,
        user_prompt=user_msg,
        response_model=InterviewInsights,
    )
