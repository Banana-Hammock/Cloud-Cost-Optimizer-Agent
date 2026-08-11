from backend.services.resource_loader import ResourceLoader

from backend.clients.infra_client import (
    InfrastructureMonitoringClient,
)

loader = ResourceLoader()

resource = loader.get_resource(0)

infra = InfrastructureMonitoringClient()

metrics = infra.get_metrics(resource.resource_id)

print(resource)

print()

print(metrics)