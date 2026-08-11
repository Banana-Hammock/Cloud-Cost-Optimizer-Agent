from backend.graph.state import CostOptimizerState
from backend.services.resource_loader import ResourceLoader
from backend.clients.km_client import KnowledgeManagerClient
from backend.clients.infra_client import InfrastructureMonitoringClient
from backend.services.anomaly_detector import CostAnomalyDetector
from backend.db.repository import RecommendationRepository


resource_loader = ResourceLoader()
anomaly_detector = CostAnomalyDetector()
km_client = KnowledgeManagerClient()
infra_client = InfrastructureMonitoringClient()
repository = RecommendationRepository()



def load_resource_node(
    state: CostOptimizerState
):

    resource = resource_loader.get_resource(state["current_index"])

    state["resource"] = resource

    return state


def anomaly_detection_node(
    state: CostOptimizerState
):

    state["anomaly"] = anomaly_detector.detect(

        state["resource"].cost_usd

    )

    return state


def knowledge_node(
    state: CostOptimizerState,
):

    state["knowledge"] = km_client.retrieve_context(

        state["resource"].resource_id

    )

    return state


def monitoring_node(
    state: CostOptimizerState,
):

    state["monitoring"] = infra_client.get_metrics(

        state["resource"].resource_id

    )

    return state

from backend.services.recommendation_service import RecommendationService

recommendation_service = RecommendationService()


def recommendation_node(
    state: CostOptimizerState,
):

    recommendation = recommendation_service.generate(

        resource=state["resource"],

        monitoring=state["monitoring"],

        knowledge=state["knowledge"],

    )

    state["recommendation"] = recommendation

    return state


def store_results_node(
    state: CostOptimizerState,
):

    inserted_id = repository.save(

        resource=state["resource"],

        monitoring=state["monitoring"],

        anomaly=state["anomaly"],

        recommendation=state["recommendation"],

    )

    state["metadata"]["mongodb_id"] = inserted_id

    return state


def return_response_node(
    state: CostOptimizerState,
):

    return state