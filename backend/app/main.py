from fastapi import FastAPI
from backend.app.database import engine, Base
from backend.app.models import user

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cloud Operations Platform")

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Cloud Ops API is running"}
