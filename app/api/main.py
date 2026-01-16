from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from fastapi.middleware.cors import CORSMiddleware

from app.reasoning.engine import analyze_startup
from app.reasoning.output_schema import StartupAssessment


app = FastAPI(
    title="Startup Intelligence Copilot",
    description="Internal reasoning API for early-stage startup assessment",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



class AnalyzeRequest(BaseModel):
    url: HttpUrl


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze", response_model=StartupAssessment)
def analyze(req: AnalyzeRequest):
    try:
        result = analyze_startup(str(req.url))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return StartupAssessment(
        url=str(req.url),
        website_signals=result["website_signals"],
        hiring_signals=result["hiring_signals"],
        judgment={
            "near_term_problems": result["findings"],
            "what_to_fix_in_30_days": [],
            "where_ai_helps": [],
            "where_ai_hurts": [],
            "what_not_to_do_yet": [],
        },
        overall_confidence=0.6,
        notes="API wrapper over deterministic reasoning engine",
    )
