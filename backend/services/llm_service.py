from backend.models.recommendation import RecommendationData
from backend.models.enums import RecommendationSource


class LLMRecommendationService:
    """
    Placeholder for Azure OpenAI integration.

    This service is intentionally isolated so that the
    implementation can later be replaced with an Azure
    OpenAI client without affecting the rest of the codebase.
    """

    def generate(
        self,
        recommendation: RecommendationData,
    ) -> RecommendationData:

        #################################################
        # Future Azure OpenAI Call
        #################################################

        recommendation.source = RecommendationSource.LLM

        return recommendation