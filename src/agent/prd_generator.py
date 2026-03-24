from src.models.feature_schema import FeatureCandidate
from src.models.input_schema import ProductContext
from src.models.insight_schema import InterviewInsights
from src.models.prd_schema import PRDDocument
from src.prompts import prd_prompt
from src.utils.llm_client import call_llm


def generate_prd(
    context: ProductContext,
    feature: FeatureCandidate,
    insights: InterviewInsights,
) -> PRDDocument:
    """Step 3: Generate a structured PRD for the selected feature."""
    user_msg = prd_prompt.USER.format(
        product_name=context.product_name,
        product_context=context.product_context,
        target_user=context.target_user,
        business_goal=context.business_goal,
        feature_json=feature.model_dump_json(indent=2),
        insights_json=insights.model_dump_json(indent=2),
    )

    return call_llm(
        system_prompt=prd_prompt.SYSTEM,
        user_prompt=user_msg,
        response_model=PRDDocument,
    )
