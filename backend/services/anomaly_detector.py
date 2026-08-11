from statistics import mean
from statistics import stdev

import pandas as pd

from backend.core.config import settings
from backend.models.anomaly import AnomalyData
from backend.models.enums import Severity


class CostAnomalyDetector:
    """
    Detects unusually expensive resources.
    """

    def __init__(self):

        self.df = pd.read_csv(settings.BILLING_DATA_PATH)

        self.avg_cost = mean(self.df["cost_usd"])

        self.std_cost = stdev(self.df["cost_usd"])

    def detect(self, monthly_cost: float) -> AnomalyData:

        z_score = (
            monthly_cost - self.avg_cost
        ) / self.std_cost

        score = min(abs(z_score) / 5, 1.0)

        if abs(z_score) < 1:

            severity = Severity.LOW

            anomaly = False

            reason = "Cost is within normal spending range."

        elif abs(z_score) < 2:

            severity = Severity.MEDIUM

            anomaly = True

            reason = "Resource cost is moderately higher than average."

        elif abs(z_score) < 3:

            severity = Severity.HIGH

            anomaly = True

            reason = "Resource exhibits significant cost deviation."

        else:

            severity = Severity.CRITICAL

            anomaly = True

            reason = "Extreme cost anomaly detected."

        return AnomalyData(

            is_anomaly=anomaly,

            anomaly_score=round(score, 3),

            severity=severity,

            reason=reason

        )