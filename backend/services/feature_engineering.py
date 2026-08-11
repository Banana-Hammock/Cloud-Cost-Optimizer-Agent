from typing import Dict

from backend.models.resource import ResourceData
from backend.models.monitoring import MonitoringData
from backend.models.knowledge import KnowledgeContext


class FeatureEngineeringService:
    """
    Combines billing, monitoring and knowledge information
    into a feature vector for the ML recommendation model.
    """

    def build_features(
        self,
        resource: ResourceData,
        monitoring: MonitoringData,
        knowledge: KnowledgeContext
    ) -> Dict:

        features = {}

        # -----------------------------
        # Billing Features
        # -----------------------------

        features["cost_usd"] = resource.cost_usd

        features["usage_quantity"] = resource.usage_quantity

        features["cloud_provider"] = resource.cloud_provider

        features["service"] = resource.service

        features["resource_type"] = resource.resource_type

        features["region"] = resource.region

        features["tags_env"] = resource.tags_env

        features["tags_team"] = resource.tags_team

        # -----------------------------
        # Infrastructure Features
        # -----------------------------

        features["cpu_avg"] = monitoring.cpu_avg

        features["cpu_max"] = monitoring.cpu_max

        features["memory_avg"] = monitoring.memory_avg

        features["memory_max"] = monitoring.memory_max

        features["network_in"] = monitoring.network_in

        features["network_out"] = monitoring.network_out

        features["disk_read_iops"] = monitoring.disk_read_iops

        features["disk_write_iops"] = monitoring.disk_write_iops

        features["running_hours"] = monitoring.running_hours_last_7d

        features["idle_days"] = monitoring.idle_days

        # -----------------------------
        # Knowledge Features
        # -----------------------------

        for key, value in knowledge.structured_features.items():

            features[key] = value

        # -----------------------------
        # Derived Features
        # -----------------------------

        features["cost_per_running_hour"] = round(
            resource.cost_usd /
            max(monitoring.running_hours_last_7d, 1),
            4
        )

        features["cpu_memory_ratio"] = round(
            monitoring.cpu_avg /
            max(monitoring.memory_avg, 1),
            4
        )

        features["network_total"] = round(
            monitoring.network_in +
            monitoring.network_out,
            4
        )

        # -----------------------------
        # Cost Category
        # -----------------------------

        if resource.cost_usd < 25:
            features["cost_category"] = "LOW"

        elif resource.cost_usd < 100:
            features["cost_category"] = "MEDIUM"

        else:
            features["cost_category"] = "HIGH"

        # -----------------------------
        # Utilization Category
        # -----------------------------

        avg_utilization = (
            monitoring.cpu_avg +
            monitoring.memory_avg
        ) / 2

        if avg_utilization < 20:
            features["utilization_category"] = "IDLE"

        elif avg_utilization < 50:
            features["utilization_category"] = "UNDERUTILIZED"

        elif avg_utilization < 80:
            features["utilization_category"] = "HEALTHY"

        else:
            features["utilization_category"] = "OVERUTILIZED"

        # -----------------------------
        # Resource Efficiency Score
        # -----------------------------

        utilization_score = (
            monitoring.cpu_avg +
            monitoring.memory_avg
        ) / 2

        cost_penalty = min(resource.cost_usd / 100, 1)

        features["resource_efficiency_score"] = round(
            utilization_score * (1 - 0.3 * cost_penalty), 2
        )

        return features