from typing import Dict
from typing import List

from pydantic import BaseModel


class KnowledgeContext(BaseModel):

    retrieved_chunks: List[str]

    structured_features: Dict[str, float]