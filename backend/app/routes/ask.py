from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.ai.ai_engine import process_question

router = APIRouter()


class QuestionRequest(BaseModel):
    question: str


@router.post(
    "/ask",
    summary="Ask MetricMind AI",
    description="Accepts a natural language business question and returns governed analytics.",
    tags=["AI Chat"]
)
def ask_ai(request: QuestionRequest, db: Session = Depends(get_db)):
    response = process_question(request.question, db)
    return response