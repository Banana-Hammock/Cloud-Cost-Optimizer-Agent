from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Cost Optimizer Agent"

    API_VERSION: str = "v1"

    DEBUG: bool = True

    HOST: str = "0.0.0.0"

    PORT: int = 8000

    MONGODB_URI: str = Field(
        default="mongodb://localhost:27017"
    )

    DATABASE_NAME: str = "cost_optimizer"

    COLLECTION_NAME: str = "recommendations"

    BILLING_DATA_PATH: str = "cost_optimizer/data/billing_records.csv"

    UTILIZATION_DATA_PATH: str = "cost_optimizer/data/resource_utilization.csv"
    
    ML_MODEL_DIRECTORY: str = "cost_optimizer/ml/ml_models"

    CONFIDENCE_THRESHOLD: float = 0.80

    ACTIVE_MODEL: str = "random_forest"

    KM_AGENT_URL: str = "http://localhost:8001"

    IM_AGENT_URL: str = "http://localhost:8002"

    model_config = SettingsConfigDict(

        env_file=".env"

    )


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()