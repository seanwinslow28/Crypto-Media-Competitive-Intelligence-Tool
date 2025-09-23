from typing import Optional, List
from pydantic import BaseModel


class IngestRequest(BaseModel):
    outlet_ids: Optional[List[str]] = None
    force_refresh: bool = False


class IngestResponse(BaseModel):
    status: str
    message: str
    outlet_count: int