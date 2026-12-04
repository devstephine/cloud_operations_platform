from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.app.database import engine, Base
from backend.app.models import user, service, health_check, incident
from backend.app.api import auth, services, incidents

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cloud Operations Platform")

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(services.router, prefix="/services", tags=["Services"])
app.include_router(incidents.router, prefix="/incidents", tags=["Incidents"])

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Cloud Ops API is running"}

# Mount the frontend folder to serve the HTML
app.mount("/ui", StaticFiles(directory="frontend", html=True), name="frontend")
