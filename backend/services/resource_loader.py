import pandas as pd

from backend.core.config import settings
from backend.models.resource import ResourceData


class ResourceLoader:
    """
    Loads Azure billing records and returns one validated
    ResourceData object at a time.
    """

    def __init__(self):

        self.df = pd.read_csv(settings.BILLING_DATA_PATH)

    def total_resources(self) -> int:

        return len(self.df)

    def get_resource(self, index: int) -> ResourceData:

        if index < 0 or index >= len(self.df):
            raise IndexError("Resource index out of range.")

        row = self.df.iloc[index]

        return ResourceData(

            date=str(row["date"]),

            account_id=str(row["account_id"]),

            cloud_provider=str(row["cloud_provider"]),

            service=str(row["service"]),

            region=str(row["region"]),

            resource_id=str(row["resource_id"]),

            resource_name=str(row["resource_name"]),

            resource_type=str(row["resource_type"]),

            cost_usd=float(row["cost_usd"]),

            usage_quantity=float(row["usage_quantity"]),

            usage_unit=str(row["usage_unit"]),

            tags_env=str(row["tags_env"]),

            tags_team=str(row["tags_team"])

        )

    def get_all_resources(self) -> list[ResourceData]:
        """
        Returns all resources as validated Pydantic models.
        """

        return [
            self.get_resource(i)
            for i in range(len(self.df))
        ]