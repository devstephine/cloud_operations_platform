from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class IncidentCreate(BaseModel):
    service_id: int
    title: str
    description: Optional[str] = None
    severity: str = "Medium"

class IncidentResponse(BaseModel):
    id: int
    service_id: int
    title: str
    description: Optional[str]
    severity: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
