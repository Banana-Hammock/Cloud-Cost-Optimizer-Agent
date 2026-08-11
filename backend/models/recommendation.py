from pydantic import BaseModel, Field

from backend.models.enums import RecommendationAction
from backend.models.enums import RecommendationSource


class RecommendationData(BaseModel):
    """
    Final recommendation returned to the frontend.
    """

    action: RecommendationAction

    explanation: str

    confidence: float = Field(
        ge=0,
        le=1
    )

    estimated_savings: float = Field(
        ge=0
    )

    source: RecommendationSource