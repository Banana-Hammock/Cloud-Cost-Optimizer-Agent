from pydantic import BaseModel


class ResourceData(BaseModel):
    """
    Represents one resource loaded from the Azure billing dataset.
    """

    date: str

    account_id: str

    cloud_provider: str

    service: str

    region: str

    resource_id: str

    resource_name: str

    resource_type: str

    cost_usd: float
    
    usage_quantity: float

    usage_unit: str

    tags_env: str

    tags_team: str