from backend.services.resource_loader import ResourceLoader
from backend.services.anomaly_detector import CostAnomalyDetector

loader = ResourceLoader()

detector = CostAnomalyDetector()

resource = loader.get_resource(0)

print(resource)

print(detector.detect(resource.cost_usd))