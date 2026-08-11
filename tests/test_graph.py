from backend.graph.graph import CostOptimizerGraph

graph = CostOptimizerGraph()

initial_state = {
    "current_index": 0,
    "resource": None,
    "anomaly": None,
    "monitoring": None,
    "knowledge": None,
    "recommendation": None,
    "metadata": {},
}

result = graph.invoke(initial_state)

print(result)