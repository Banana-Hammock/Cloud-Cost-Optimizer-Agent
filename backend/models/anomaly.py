from pydantic import BaseModel, Field

from backend.models.enums import Severity


class AnomalyData(BaseModel):
    """
    Represents the result of the anomaly detection stage.
    """

    is_anomaly: bool

    anomaly_score: float = Field(
        ge=0.0,
        le=1.0,
        description="Normalized anomaly score."
    )

    severity: Severity

    reason: str