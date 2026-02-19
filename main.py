from fastapi import FastAPI
from .routes import router

app = FastAPI(title="FitNova API")

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
