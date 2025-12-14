from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter()


class OnboardSubmit(BaseModel):
    pronunciation_transcript: str | None = None
    description_transcript: str | None = None
    grammar_answers: list | None = None
    free_speech: str | None = None


@router.post('/submit')
async def submit_onboarding(inp: OnboardSubmit):
    try:
        # Lazy import of GPT services to avoid heavy imports at module import time
        from services.gpt_service import evaluate_onboarding_results, generate_course_for_level

        scores = await evaluate_onboarding_results(inp.dict())
        course = await generate_course_for_level(scores['level'])
        return {"scores": scores, "course": course}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
