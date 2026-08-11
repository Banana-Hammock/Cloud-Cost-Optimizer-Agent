from langgraph.graph import StateGraph
from langgraph.graph import END

from backend.graph.state import CostOptimizerState

from backend.graph.nodes import (
    load_resource_node,
    anomaly_detection_node,
    knowledge_node,
    monitoring_node,
    recommendation_node,
    store_results_node,
    return_response_node,
)


class CostOptimizerGraph:

    def __init__(self):

        workflow = StateGraph(CostOptimizerState)

        # Register nodes
        workflow.add_node(
            "load_resource",
            load_resource_node,
        )

        workflow.add_node(
            "detect_anomaly",
            anomaly_detection_node,
        )

        workflow.add_node(
            "knowledge",
            knowledge_node,
        )

        workflow.add_node(
            "monitoring",
            monitoring_node,
        )

        workflow.add_node(
            "recommendation",
            recommendation_node,
        )

        workflow.add_node(
            "store_results",
            store_results_node,
        )

        workflow.add_node(
            "return_response",
            return_response_node,
        )

        # Entry point
        workflow.set_entry_point(
            "load_resource"
        )

        # Flow
        workflow.add_edge(
            "load_resource",
            "detect_anomaly",
        )

        workflow.add_edge(
            "detect_anomaly",
            "knowledge",
        )

        workflow.add_edge(
            "knowledge",
            "monitoring",
        )

        workflow.add_edge(
            "monitoring",
            "recommendation",
        )

        workflow.add_edge(
            "recommendation",
            "store_results",
        )

        workflow.add_edge(
            "store_results",
            "return_response",
        )

        workflow.add_edge(
            "return_response",
            END,
        )

        self.graph = workflow.compile()

    def invoke(
        self,
        state: CostOptimizerState,
    ):

        return self.graph.invoke(
            state
        )