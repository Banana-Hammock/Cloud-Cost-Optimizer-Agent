from pydantic import BaseModel


class OptimizeRequest(BaseModel):

    resource_index: int


class HealthResponse(BaseModel):

    status: str