from pathlib import Path

import joblib
import pandas as pd

from backend.core.config import settings
from backend.models.prediction import (
    PredictionData,
    RecommendationSource,
)


class PredictionService:

    def __init__(self):

        model_directory = (

            Path(__file__).parent

            / "ml_models"

            / settings.ACTIVE_MODEL

        )

        self.classifier = joblib.load(
            model_directory / "action_classifier.pkl"
        )

        self.regressor = joblib.load(
            model_directory / "savings_regressor.pkl"
        )

        self.label_encoder = joblib.load(
            model_directory / "label_encoder.pkl"
        )

    def predict(
        self,
        features: dict
    ) -> PredictionData:

        feature_df = pd.DataFrame([features])

        encoded_action = self.classifier.predict(
            feature_df
        )[0]

        action = self.label_encoder.inverse_transform(
            [encoded_action]
        )[0]

        probabilities = self.classifier.predict_proba(
            feature_df
        )[0]

        confidence = float(
            max(probabilities)
        )

        savings = float(

            self.regressor.predict(
                feature_df
            )[0]

        )

        llm_required = (

            confidence <
            settings.CONFIDENCE_THRESHOLD

        )

        return PredictionData(

            action=action,

            confidence=round(
                confidence,
                3
            ),

            estimated_savings=round(
                savings,
                2
            ),

            recommendation_source=RecommendationSource.ML,

            llm_fallback_required=llm_required

        )