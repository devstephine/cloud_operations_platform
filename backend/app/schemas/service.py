from pydantic import BaseModel
from datetime import datetime

class ServiceCreate(BaseModel):
    name: str
    url: str

class ServiceResponse(BaseModel):
    id: int
    name: str
    url: str
    created_at: datetime

    class Config:
        from_attributes = True
