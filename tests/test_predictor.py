from backend.ml.predictor import PredictionService


predictor = PredictionService()

sample = {

    "cloud_provider": "AWS",

    "service": "EC2",

    "resource_type": "t3.xlarge",

    "region": "us-east-1",

    "tags_env": "development",

    "tags_team": "platform",

    "cost_usd": 42.7,

    "cpu_avg": 18,

    "memory_avg": 23,

    "network_in": 1.2,

    "network_out": 0.8,

    "running_hours": 52,

    "idle_days": 4,

    "cost_category": "MEDIUM",

    "utilization_category": "UNDERUTILIZED",

    "resource_efficiency_score": 24.5

}

prediction = predictor.predict(sample)

print(prediction)