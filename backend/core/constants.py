from models.enums import RecommendationAction

SUPPORTED_RESOURCE_TYPES = [
    "Virtual Machine",
    "Storage Account",
    "App Service",
    "SQL Database",
    "Load Balancer",
]

SUPPORTED_REGIONS = [
    "East US",
    "West US",
    "Central India",
    "Southeast Asia",
]

NUMERICAL_FEATURES = [
    "monthly_cost",
    "cpu_avg",
    "memory_avg",
    "network_avg",
    "idle_days",
    "uptime_percent",
    "request_count",
]

CATEGORICAL_FEATURES = [
    "resource_type",
    "service_name",
    "region",
]

ALLOWED_ACTIONS = [
    RecommendationAction.KEEP,
    RecommendationAction.DOWNSIZE,
    RecommendationAction.SHUTDOWN_SCHEDULE,
    RecommendationAction.MOVE_STORAGE,
    RecommendationAction.REVIEW,
]