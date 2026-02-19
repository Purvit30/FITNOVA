from fastapi import APIRouter, Depends, HTTPException
from . import models
from .auth import create_access_token, get_current_user, require_role
from datetime import datetime
from typing import List
from .ml.predictor import Predictor

router = APIRouter()

predictor = Predictor()


@router.post('/auth/register', response_model=models.User)
def register(user: models.UserCreate):
    # Prototype: return a fake user; replace with DB create
    return models.User(id=1, email=user.email, full_name=user.full_name, role='user')


@router.post('/auth/token', response_model=models.AuthToken)
def token():
    # In production implement OAuth2 password flow. Prototype returns a demo token.
    token = create_access_token({"sub": 1, "email": "demo@example.com", "role": "user"})
    return models.AuthToken(access_token=token)


@router.post('/data/ingest')
def ingest(data: models.HealthData, user=Depends(get_current_user)):
    # Persist incoming health data. Prototype: echo
    return {"received": True, "data": data.dict()}


@router.get('/ml/predict')
def ml_predict(user=Depends(get_current_user)):
    # Return simple predictions based on stored data (stub)
    forecast = predictor.predict_risk(user_id=user['id'])
    return {"predictions": forecast}


@router.post('/chat/query')
def chat(query: models.ChatQuery, user=Depends(get_current_user)):
    # Very simple rule-based assistant using user data + ML results
    reply = f"Hello — based on your recent data, I recommend improving sleep and moderate cardio. (stub)"
    return {"answer": reply}


@router.get('/reports/weekly')
def weekly_report(user=Depends(get_current_user)):
    # Generate a simple weekly summary (prototype)
    return {"user_id": user['id'], "summary": "Weekly report stub"}


@router.post('/telemedicine/share')
def share_report(user=Depends(get_current_user)):
    # Prototype: simulate sharing a report with a clinician
    return {"shared": True, "shared_with": "doctor@example.com"}
