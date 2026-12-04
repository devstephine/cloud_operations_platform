from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from datetime import datetime
from backend.app.database import Base

class HealthCheck(Base):
    __tablename__ = "health_checks"

    id = Column(Integer, primary_key=True, index=True)
    service_id = Column(Integer, ForeignKey("services.id"))
    status = Column(String) # "UP" or "DOWN"
    response_time_ms = Column(Float, nullable=True)
    checked_at = Column(DateTime, default=datetime.utcnow)
