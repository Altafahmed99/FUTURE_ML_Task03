from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import os

from src.data_loader import DataLoader
from src.nlp_engine import NLPEngine
from src.matcher import Matcher
from src.skills_db import get_all_skills

app = FastAPI(title="AI Resume Screening Dashboard")

# Resolve the project root for file paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Enable CORS for frontend connectivity
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize ML Engines with safety checks
try:
    nlp_engine = NLPEngine()
    matcher = Matcher()
    print("AI Engines initialized successfully.")
except Exception as e:
    print(f"Warning: AI Engines failed to initialize: {e}")
    nlp_engine = None
    matcher = None

@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    """Serves the frontend dashboard."""
    index_path = os.path.join(BASE_DIR, "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>Dashboard Error</h1><p>index.html not found in project root.</p>"

@app.get("/health")
def health_check():
    """Verify that the API is online."""
    return {"status": "online", "message": "Resume Screening API is active."}

@app.post("/analyze")
async def analyze_resume(text: str = Form(...)):
    """Extracts skills and entities from a raw resume summary."""
    if not nlp_engine:
        raise HTTPException(status_code=503, detail="NLP Engine not initialized. Run trainer.py first.")
    if not text:
        raise HTTPException(status_code=400, detail="No text provided")
    analysis = nlp_engine.analyze_resume(text)
    return analysis

@app.post("/screen")
async def screen_candidates(
    job_description: str = Form(...),
    files: List[UploadFile] = File(...)
):
    """
    Ranks multiple uploaded resumes against a single Job Description.
    """
    if not nlp_engine or not matcher:
        raise HTTPException(status_code=503, detail="AI Engines not available. Check server logs.")
    # 1. Analyze the Job Description requirements
    jd_analysis = nlp_engine.analyze_resume(job_description)
    jd_skills = jd_analysis["skills"]

    results = []
    
    # 2. Process each resume file provided
    for file in files:
        # Read the resume content
        content = await file.read()
        text = DataLoader.extract_text(file_bytes=content, filename=file.filename)
        
        # Analyze the candidate's profile
        resume_analysis = nlp_engine.analyze_resume(text)
        
        # Score the match
        scores = matcher.calculate_composite_score(
            text, job_description, 
            resume_analysis["skills"], jd_skills
        )
        
        # Identify matched and missing skills
        gap = matcher.identify_skill_gap(resume_analysis["skills"], jd_skills)
        
        results.append({
            "candidate_name": file.filename,
            "composite_score": scores["composite_score"],
            "tfidf_score": scores["tfidf_score"],
            "skill_score": scores["skill_score"],
            "matched_skills": gap["matched_skills"],
            "missing_skills": gap["missing_skills"],
            "experience_years": resume_analysis["experience_years"],
            "ai_category": resume_analysis["predicted_category"],
            "tier": "Evaluation pending"
        })

    # 3. Rank and label the results
    ranked_candidates = matcher.rank_candidates(results)
    
    return {
        "job_role": jd_analysis.get("predicted_category", "Custom Role"),
        "total_screened": len(files),
        "rankings": ranked_candidates
    }

@app.get("/search_pool")
async def search_pool(category: str = "Data Science", count: int = 5):
    """
    Simulates searching the 66k dataset for similar candidates.
    Supports both category and text keyword matching.
    """
    csv_path = os.path.join(BASE_DIR, "data", "Dataset", "Resume", "Resume.csv")
    df = DataLoader.load_csv_dataset(csv_path, nrows=5000) # Sample for speed
    
    if df is not None:
        # Search in both 'category' and 'text' columns
        mask = (
            df['category'].str.contains(category, case=False, na=False) |
            df['text'].str.contains(category, case=False, na=False)
        )
        matches = df[mask].head(count)
        return matches.to_dict(orient='records')
    
    return {"message": f"Dataset not found at {csv_path}"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
