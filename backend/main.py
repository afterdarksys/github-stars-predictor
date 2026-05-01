from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

from ml_model import get_baseline_prediction
from ai_analyzer import analyze_repository_concept

app = FastAPI(title="GitHub Stars Predictor API")

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RepoPredictionRequest(BaseModel):
    name: str
    description: str
    topics: List[str] = []
    has_readme: bool = True

class RepoPredictionResponse(BaseModel):
    predicted_stars: int
    baseline_stars: int
    ai_multiplier: float
    explanation: str
    ai_used: bool

@app.post("/predict", response_model=RepoPredictionResponse)
async def predict_stars(request: RepoPredictionRequest):
    repo_data = request.model_dump()
    
    # 1. Get ML Baseline
    baseline = get_baseline_prediction(repo_data)
    
    # 2. Get AI Analysis (multiplier and explanation)
    ai_result = analyze_repository_concept(repo_data)
    
    # 3. Calculate Final Prediction
    multiplier = ai_result["multiplier"]
    final_stars = int(baseline * multiplier)
    
    return RepoPredictionResponse(
        predicted_stars=final_stars,
        baseline_stars=int(baseline),
        ai_multiplier=multiplier,
        explanation=ai_result["explanation"],
        ai_used=ai_result["ai_used"]
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
