from pprint import pprint

from backend.clients.infra_client import InfrastructureMonitoringClient
from backend.clients.km_client import KnowledgeManagerClient
from backend.services.feature_engineering import FeatureEngineeringService
from backend.services.resource_loader import ResourceLoader

loader = ResourceLoader()

resource = loader.get_resource(0)

infra = InfrastructureMonitoringClient()

km = KnowledgeManagerClient()

monitoring = infra.get_metrics(resource.resource_id)

knowledge = km.retrieve_context(resource.resource_id)

feature_service = FeatureEngineeringService()

features = feature_service.build_features(
    resource,
    monitoring,
    knowledge
)

pprint(features)