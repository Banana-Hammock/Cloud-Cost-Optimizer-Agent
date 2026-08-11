import pandas as pd

from backend.core.config import settings
from backend.models.monitoring import MonitoringData


class InfrastructureMonitoringClient:
    """
    Mock Infrastructure Monitoring client.

    Instead of calling an external API, this implementation
    loads metrics from the utilization dataset.
    """

    def __init__(self):

        self.df = pd.read_csv(
            settings.UTILIZATION_DATA_PATH
        )

    def get_metrics(
        self,
        resource_id: str
    ) -> MonitoringData:

        rows = self.df[
            self.df["resource_id"] == resource_id
        ]

        if rows.empty:

            raise ValueError(
                f"No monitoring data found for {resource_id}"
            )

        row = rows.iloc[0]

        running_hours = int(
            row["running_hours_last_7d"]
        )

        idle_days = max(
            0,
            7 - round(running_hours / 24)
        )

        return MonitoringData(

            timestamp=str(row["timestamp"]),

            cloud_provider=str(
                row["cloud_provider"]
            ),

            resource_id=str(
                row["resource_id"]
            ),

            resource_name=str(
                row["resource_name"]
            ),

            resource_type=str(
                row["resource_type"]
            ),

            cpu_avg=float(
                row["cpu_avg_percent"]
            ),

            cpu_max=float(
                row["cpu_max_percent"]
            ),

            memory_avg=float(
                row["memory_avg_percent"]
            ),

            memory_max=float(
                row["memory_max_percent"]
            ),

            network_in=float(
                row["network_in_gbps"]
            ),

            network_out=float(
                row["network_out_gbps"]
            ),

            disk_read_iops=int(
                row["disk_read_iops"]
            ),

            disk_write_iops=int(
                row["disk_write_iops"]
            ),

            running_hours_last_7d=running_hours,

            idle_days=idle_days

        )