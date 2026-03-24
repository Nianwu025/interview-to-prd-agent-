from src.models.feature_schema import FeatureRecommendations
from src.models.input_schema import ProductContext
from src.models.insight_schema import InterviewInsights
from src.prompts import feature_prompt
from src.utils.llm_client import call_llm


def recommend_features(
    context: ProductContext, insights: InterviewInsights
) -> FeatureRecommendations:
    """Step 2: Recommend top-3 candidate features based on extracted insights."""
    user_msg = feature_prompt.USER.format(
        product_name=context.product_name,
        product_context=context.product_context,
        target_user=context.target_user,
        business_goal=context.business_goal,
        focus_area=context.focus_area or "General",
        constraints=context.constraints or "None specified",
        insights_json=insights.model_dump_json(indent=2),
    )

    return call_llm(
        system_prompt=feature_prompt.SYSTEM,
        user_prompt=user_msg,
        response_model=FeatureRecommendations,
    )
