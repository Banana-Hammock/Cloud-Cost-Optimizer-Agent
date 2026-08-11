from enum import Enum


class RecommendationAction(str, Enum):

    KEEP = "KEEP"

    DOWNSIZE = "DOWNSIZE"

    SHUTDOWN_SCHEDULE = "SHUTDOWN_SCHEDULE"

    MOVE_STORAGE = "MOVE_STORAGE"

    REVIEW = "REVIEW"


class RecommendationSource(str, Enum):

    ML = "ML"

    GPT = "GPT"

    LLM = "LLM"


class Severity(str, Enum):

    LOW = "LOW"

    MEDIUM = "MEDIUM"

    HIGH = "HIGH"

    CRITICAL = "CRITICAL"