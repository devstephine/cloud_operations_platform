from fastapi import FastAPI
from backend.app.database import engine, Base
from backend.app.models import user, service, health_check
from backend.app.api import auth, services

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cloud Operations Platform")

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(services.router, prefix="/services", tags=["Services"])

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Cloud Ops API is running"}
