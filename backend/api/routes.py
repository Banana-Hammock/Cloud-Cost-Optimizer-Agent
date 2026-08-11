from fastapi import APIRouter
from fastapi import Depends

from backend.api.schemas import (
    OptimizeRequest,
    HealthResponse,
)

from backend.api.dependencies import (
    get_graph,
)

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
)
def health():

    return HealthResponse(
        status="healthy"
    )


@router.post("/optimize")
def optimize(
    request: OptimizeRequest,
    graph=Depends(get_graph),
):

    initial_state = {

        "current_index": request.resource_index,

        "resource": None,

        "anomaly": None,

        "monitoring": None,

        "knowledge": None,

        "recommendation": None,

        "metadata": {},

    }

    result = graph.invoke(
        initial_state
    )

    return result