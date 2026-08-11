from backend.models.knowledge import KnowledgeContext


class KnowledgeManagerClient:
    """
    Mock client for the Knowledge Manager Agent.

    Retrieves enterprise knowledge relevant to a cloud
    resource.
    """

    def __init__(self):
        pass

    def retrieve_context(self, resource_id: str) -> KnowledgeContext:
        """
        Returns mocked enterprise knowledge.

        Parameters
        ----------
        resource_id : str

        Returns
        -------
        KnowledgeContext
        """

        # TODO:
        # Replace with actual Knowledge Manager API.

        return KnowledgeContext(
            retrieved_chunks=[
                "Development VMs should be shut down outside business hours.",
                "Resources with CPU utilization below 20% for more than 30 days should be evaluated for downsizing.",
                "Storage accounts with infrequent access should be migrated to Cool or Archive tiers."
            ],
            structured_features={
                "recommended_shutdown": 1.0,
                "recommended_downsize": 1.0,
                "storage_optimization": 0.0
            }
        )