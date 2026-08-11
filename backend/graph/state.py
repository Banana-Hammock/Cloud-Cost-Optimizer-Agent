from typing import Any

from typing_extensions import TypedDict

from backend.models.resource import ResourceData
from backend.models.monitoring import MonitoringData
from backend.models.knowledge import KnowledgeContext
from backend.models.anomaly import AnomalyData
from backend.models.recommendation import RecommendationData


class CostOptimizerState(TypedDict):

    current_index: int

    resource: ResourceData | None

    anomaly: AnomalyData | None

    monitoring: MonitoringData | None

    knowledge: KnowledgeContext | None

    recommendation: RecommendationData | None

    metadata: dict[str, Any]