from fastapi import FastAPI
from backend.app.database import engine, Base
from backend.app.models import user
from backend.app.api import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cloud Operations Platform")

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Cloud Ops API is running"}

