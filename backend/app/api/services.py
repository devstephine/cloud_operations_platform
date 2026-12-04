from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import httpx
import time
from backend.app.database import SessionLocal
from backend.app.models.service import Service
from backend.app.models.health_check import HealthCheck
from backend.app.models.user import User
from backend.app.schemas.service import ServiceCreate, ServiceResponse
from backend.app.api.auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ServiceResponse)
def create_service(service: ServiceCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    new_service = Service(name=service.name, url=service.url)
    db.add(new_service)
    db.commit()
    db.refresh(new_service)
    return new_service

@router.get("/", response_model=List[ServiceResponse])
def get_services(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Service).all()

@router.post("/{service_id}/check")
def check_service(service_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = db.query(Service).filter(Service.id == service_id).first()
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")

    status = "DOWN"
    response_time = None

    try:
        start = time.time()
        response = httpx.get(service.url, timeout=5.0, follow_redirects=True)
        end = time.time()
        
        response_time = round((end - start) * 1000, 2)
        if response.status_code == 200:
            status = "UP"
    except Exception:
        pass

    new_check = HealthCheck(service_id=service.id, status=status, response_time_ms=response_time)
    db.add(new_check)
    db.commit()

    return {"service": service.name, "status": status, "response_time_ms": response_time}
