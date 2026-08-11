from pydantic import BaseModel


class MonitoringData(BaseModel):
    """
    Represents infrastructure metrics returned by the
    Infrastructure Monitoring Agent.
    """

    timestamp: str

    cloud_provider: str

    resource_id: str

    resource_name: str

    resource_type: str

    cpu_avg: float

    cpu_max: float

    memory_avg: float

    memory_max: float

    network_in: float

    network_out: float

    disk_read_iops: int

    disk_write_iops: int

    running_hours_last_7d: int

    idle_days: int