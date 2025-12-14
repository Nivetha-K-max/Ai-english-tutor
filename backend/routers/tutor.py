from fastapi import APIRouter, Body
from pydantic import BaseModel


router = APIRouter()


class TutorRequest(BaseModel):
	sessionId: str
	transcript: str
	userLevel: str = 'intermediate'
	lessonContext: dict = None


@router.post('/respond')
async def tutor_respond(req: TutorRequest):
	# Lazy import to avoid heavy OpenAI dependencies at module import
	try:
		from services.gpt_service import get_tutor_response
		result = await get_tutor_response(req.transcript, req.userLevel, req.lessonContext)
		return result
	except Exception:
		return {"replyText": "(mock) Tutor response unavailable - server missing LLM config.", "feedback": {}}