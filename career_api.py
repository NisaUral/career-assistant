import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()
from career_core import evaluate_mbti, recommend_profile

app = FastAPI(title="Career Recommendation API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class MbtiPayload(BaseModel):
    answers: list[str]

class ProfilePayload(BaseModel):
    interests: str
    skills: str
    experience: str | None = None

@app.post("/evaluate-mbti")
def api_evaluate_mbti(payload: MbtiPayload):
    return evaluate_mbti(payload.answers)

@app.post("/recommend-profile")
def api_recommend_profile(payload: ProfilePayload):
    return recommend_profile(payload.interests, payload.skills, payload.experience or "")

