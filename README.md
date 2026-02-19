# FitNova

FitNova — AI-powered personalized health monitoring and prediction platform (prototype scaffold).

This repository contains a starter scaffold: a FastAPI backend with authentication, data ingestion endpoints, ML prediction stubs, a simple chatbot endpoint, and Docker compose for local run.

Quick start (macOS / Linux):

1. Backend: change to `backend/` and create a virtualenv (or use Docker).

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

2. Or run with Docker Compose:

```bash
docker-compose up --build
```

Open API docs at http://localhost:8000/docs

Next steps: implement production ML models, wearable integrations, frontend dashboard, and HIPAA-compliant hosting.
