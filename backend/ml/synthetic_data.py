import random
from pathlib import Path

import numpy as np
import pandas as pd

from backend.core.config import settings


class SyntheticDataGenerator:

    def __init__(self):

        random.seed(42)
        np.random.seed(42)

        self.billing_df = pd.read_csv(
            settings.BILLING_DATA_PATH
        )

        self.monitoring_df = pd.read_csv(
            settings.UTILIZATION_DATA_PATH
        )

        self.dataset = self.billing_df.merge(
            self.monitoring_df,
            on="resource_id",
            how="inner",
            suffixes=("", "_monitor"),
        )

        duplicate_columns = [
            "cloud_provider_monitor",
            "resource_name_monitor",
            "resource_type_monitor",
        ]

        for col in duplicate_columns:
            if col in self.dataset.columns:
                self.dataset.drop(columns=col, inplace=True)

        print(f"Billing rows    : {len(self.billing_df)}")
        print(f"Monitoring rows : {len(self.monitoring_df)}")
        print(f"Merged rows     : {len(self.dataset)}")


    ###############################################################
    # Helper Functions
    ###############################################################

    def _noise(self, value, percentage):

        multiplier = np.random.normal(
            1,
            percentage
        )

        return value * multiplier

    def _clip(self, value, minimum, maximum):

        return max(
            minimum,
            min(
                maximum,
                value
            )
        )

    ###############################################################
    # Derived Features
    ###############################################################

    def _cost_category(self, cost):

        if cost < 25:
            return "LOW"

        elif cost < 100:
            return "MEDIUM"

        return "HIGH"

    def _utilization_category(
        self,
        cpu,
        memory
    ):

        avg = (cpu + memory) / 2

        if avg < 20:
            return "IDLE"

        elif avg < 50:
            return "UNDERUTILIZED"

        elif avg < 80:
            return "HEALTHY"

        return "OVERUTILIZED"

    def _resource_efficiency(
        self,
        cpu,
        memory,
        cost
    ):

        utilization = (cpu + memory) / 2

        penalty = min(cost / 100, 1)

        score = utilization * (1 - 0.30 * penalty)

        return round(score, 2)

    ###############################################################
    # Correlated Resource Generation
    ###############################################################

    def _generate_resource(self, row):

        cpu = self._clip(

            self._noise(
                row.cpu_avg_percent,
                0.10
            ),

            1,
            100

        )

        memory = self._clip(

            cpu +
            np.random.normal(0, 10),

            1,
            100

        )

        network_in = abs(

            row.network_in_gbps *

            (cpu / max(row.cpu_avg_percent, 1)) *

            np.random.normal(1, 0.15)

        )

        network_out = abs(

            row.network_out_gbps *

            (cpu / max(row.cpu_avg_percent, 1)) *

            np.random.normal(1, 0.15)

        )

        running_hours = int(

            self._clip(

                self._noise(
                    row.running_hours_last_7d,
                    0.07
                ),

                0,

                168

            )

        )

        idle_days = max(

            0,

            7 - round(running_hours / 24)

        )

        cost = self._clip(

            self._noise(
                row.cost_usd,
                0.08
            ),

            5,

            2000

        )

        sample = {

            "cloud_provider": row.cloud_provider,

            "service": row.service,

            "resource_type": row.resource_type,

            "region": row.region,

            "tags_env": row.tags_env,

            "tags_team": row.tags_team,

            "cost_usd": round(cost, 2),

            "cpu_avg": round(cpu, 2),

            "memory_avg": round(memory, 2),

            "network_in": round(network_in, 3),

            "network_out": round(network_out, 3),

            "running_hours": running_hours,

            "idle_days": idle_days,

        }

        sample["cost_category"] = self._cost_category(
            sample["cost_usd"]
        )

        sample["utilization_category"] = self._utilization_category(
            sample["cpu_avg"],
            sample["memory_avg"]
        )

        sample["resource_efficiency_score"] = self._resource_efficiency(
            sample["cpu_avg"],
            sample["memory_avg"],
            sample["cost_usd"]
        )

        return sample
    
    
    ###############################################################
    # Recommendation Logic
    ###############################################################

    def _recommendation_scores(
        self,
        sample
    ):

        cpu = sample["cpu_avg"]
        memory = sample["memory_avg"]
        idle = sample["idle_days"]
        cost = sample["cost_usd"]

        downsize = 0
        shutdown = 0
        keep = 0
        review = 0

        # -------------------------
        # KEEP
        # -------------------------

        keep += sample["cpu_avg"] * 0.55
        keep += sample["memory_avg"] * 0.35

        if sample["tags_env"].lower() == "production":
            keep += 20

        # -------------------------
        # DOWNSIZE
        # -------------------------

        downsize += max(0, 45 - sample["cpu_avg"]) * 1.4
        downsize += max(0, 45 - sample["memory_avg"]) * 1.1
        downsize += sample["cost_usd"] * 0.18

        # -------------------------
        # SHUTDOWN
        # -------------------------

        shutdown += idle * 12

        if sample["tags_env"].lower() != "production":
            shutdown += 50

        
        # -------------------------
        # REVIEW
        # -------------------------

        review = 0

        avg_utilization = (
            sample["cpu_avg"] +
            sample["memory_avg"]
        ) / 2

        if 25 <= avg_utilization <= 75:
            review += 75

        if 30 <= sample["cost_usd"] <= 170:
            review += 45

        if sample["idle_days"] in [1, 2, 3]:
            review += 35

        return {

            "KEEP": keep,

            "DOWNSIZE": downsize,

            "SHUTDOWN_SCHEDULE": shutdown,

            "REVIEW": review

        }


    ################################################################
    # Choose Action
    ################################################################

    def _choose_action(
        self,
        scores,
        threshold=15
    ):

        ordered = sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        best_action, best_score = ordered[0]
        _, second_score = ordered[1]

        difference = best_score - second_score

        # Strong winner
        if difference >= threshold:
            return best_action

        # Otherwise simply choose the highest score
        return best_action

    ###############################################################
    # Estimated Savings
    ###############################################################

    def _estimated_savings(
        self,
        action,
        cost
    ):

        if action == "KEEP":

            multiplier = np.random.normal(
                0.02,
                0.01
            )

        elif action == "DOWNSIZE":

            multiplier = np.random.normal(
                0.35,
                0.08
            )

        elif action == "SHUTDOWN_SCHEDULE":

            multiplier = np.random.normal(
                0.65,
                0.12
            )

        elif action == "MOVE_STORAGE":

            multiplier = np.random.normal(
                0.22,
                0.05
            )

        else:

            multiplier = np.random.normal(
                0.10,
                0.04
            )

        multiplier = max(
            0,
            multiplier
        )

        return round(
            cost * multiplier,
            2
        )

    ###############################################################
    # Historical Confidence
    ###############################################################

    def _historical_confidence(
        self,
        action
    ):

        ranges = {

            "KEEP": (0.78, 0.99),

            "DOWNSIZE": (0.62, 0.94),

            "SHUTDOWN_SCHEDULE": (0.60, 0.93),

            "MOVE_STORAGE": (0.58, 0.91),

            "REVIEW": (0.45, 0.82)

        }

        low, high = ranges[action]

        return round(
            random.uniform(
                low,
                high
            ),
            2
        )

   
        ###############################################################
    # Dataset Generation
    ###############################################################

    def generate_dataset(
        self,
        target_size=10000
    ):

        synthetic_rows = []

        for _ in range(target_size):

            row = self.dataset.sample(1).iloc[0]

            sample = self._generate_resource(row)

            scores = self._recommendation_scores(sample)

            # Choose the highest scoring recommendation
            action = self._choose_action(scores)

            savings = self._estimated_savings(
                action,
                sample["cost_usd"]
            )

            confidence = self._historical_confidence(
                action
            )

            sample["recommended_action"] = action
            sample["estimated_savings"] = savings
            sample["historical_confidence"] = confidence

            synthetic_rows.append(sample)

        return pd.DataFrame(synthetic_rows)

    ###############################################################
    # Save Dataset
    ###############################################################

    def save_dataset(
        self,
        dataframe,
        filename="training_dataset.csv"
    ):

        output_path = (
            Path(__file__).parent / filename
        )

        dataframe.to_csv(
            output_path,
            index=False
        )

        print("\nDataset saved successfully.")

        print(f"\nLocation : {output_path}")

        print(f"Rows     : {len(dataframe)}")

        print("\nClass Distribution\n")

        print(
            dataframe[
                "recommended_action"
            ].value_counts()
        )


if __name__ == "__main__":

    generator = SyntheticDataGenerator()

    dataset = generator.generate_dataset(
        target_size=10000
    )

    generator.save_dataset(dataset)

    print("\nFirst Five Rows\n")

    print(dataset.head())