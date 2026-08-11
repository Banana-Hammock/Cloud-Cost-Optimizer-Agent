from backend.models.recommendation import RecommendationData
from backend.models.resource import ResourceData
from backend.models.monitoring import MonitoringData
from backend.models.knowledge import KnowledgeContext
from backend.services.feature_engineering import FeatureEngineeringService
from backend.services.savings import SavingsCalculator
from backend.ml.predictor import PredictionService
from backend.services.llm_service import LLMRecommendationService
from backend.models.enums import RecommendationSource


class RecommendationService:

    def __init__(self):

        self.feature_engineering = FeatureEngineeringService()

        self.predictor = PredictionService()

        self.savings = SavingsCalculator()

        self.llm_service = LLMRecommendationService()

    def generate(
        self,
        resource: ResourceData,
        monitoring: MonitoringData,
        knowledge: KnowledgeContext,
    ) -> RecommendationData:

        ###################################################
        # Feature Engineering
        ###################################################

        features = self.feature_engineering.build_features(

            resource=resource,

            monitoring=monitoring,

            knowledge=knowledge,

        )

        ###################################################
        # ML Prediction
        ###################################################

        prediction = self.predictor.predict(
            features
        )

        ###################################################
        # Savings
        ###################################################

        estimated_savings = self.savings.calculate(
            prediction.estimated_savings
        )

        ###################################################
        # Explanation
        ###################################################

        explanation = self._build_explanation(
            prediction.action,
            prediction.confidence,
        )

        ###################################################
        # ML Recommendation
        ###################################################

        recommendation = RecommendationData(

            action=prediction.action,

            explanation=explanation,

            confidence=prediction.confidence,

            estimated_savings=estimated_savings,

            source=RecommendationSource.ML,

        )

        ###################################################
        # Optional LLM Enhancement
        ###################################################

        if prediction.llm_fallback_required:

            recommendation = self.llm_service.generate(
                recommendation
            )

        return recommendation

    ###################################################
    # Private Methods
    ###################################################

    def _build_explanation(

        self,

        action: str,

        confidence: float,

    ) -> str:

        explanations = {

            "KEEP":

                "Current utilization appears healthy. No immediate optimization is recommended.",

            "DOWNSIZE":

                "Resource utilization is consistently below expected levels. Consider moving to a smaller instance.",

            "SHUTDOWN_SCHEDULE":

                "Resource shows extended idle periods. Scheduling automatic shutdowns could reduce unnecessary costs.",

            "REVIEW":

                "The resource requires manual review because multiple optimization strategies appear equally suitable."

        }

        explanation = explanations.get(

            action,

            "No recommendation available."

        )

        return (

            f"{explanation} "

            f"(Model Confidence: {confidence:.2f})"

        )