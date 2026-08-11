from enum import Enum

from pydantic import BaseModel


class RecommendationSource(str, Enum):

    ML = "ML"

    LLM = "LLM"


class PredictionData(BaseModel):

    action: str

    confidence: float

    estimated_savings: float

    recommendation_source: RecommendationSource

    llm_fallback_required: bool