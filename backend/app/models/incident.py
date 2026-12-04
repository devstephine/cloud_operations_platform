from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from backend.app.database import Base

class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    service_id = Column(Integer, ForeignKey("services.id"))
    title = Column(String, nullable=False)
    description = Column(String)
    severity = Column(String, default="Medium") # Low, Medium, High, Critical
    status = Column(String, default="Open") # Open, Investigating, Resolved
    created_at = Column(DateTime, default=datetime.utcnow)
