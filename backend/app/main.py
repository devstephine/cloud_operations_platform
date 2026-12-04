from fastapi import FastAPI

app = FastAPI(title="Cloud Operations Platform")

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Cloud Ops API is running"}
