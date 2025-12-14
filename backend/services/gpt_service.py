import os
import asyncio
from typing import Dict, Any

import openai

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
if OPENAI_API_KEY:
	openai.api_key = OPENAI_API_KEY


SYSTEM_PROMPT = (
	"You are a friendly, calm, patient English-speaking mentor. "
	"You correct grammar gently without interrupting the conversation flow. "
	"You focus on improving user speaking confidence. Give short, natural replies. "
	"Adjust difficulty based on user level. Always speak like a human conversation partner. "
	"When asked to evaluate, return a JSON object with fields: replyText, feedback (corrected, explanation, practice, scores), level.")


async def get_tutor_response(transcript: str, user_level: str = 'B1', lesson_context: dict | None = None) -> Dict[str, Any]:
	"""Call OpenAI chat to get tutor response and structured feedback.

	Returns a dict with 'replyText', 'feedback' and optional 'audioUrl'.
	"""
	if not OPENAI_API_KEY:
		# simple offline mock
		return {
			"replyText": f"Tutor: I heard: {transcript}",
			"feedback": {
				"corrected": transcript,
				"explanation": "API key not configured; this is a mock.",
				"practice": f"Please repeat: {transcript}",
				"scores": {"pronunciation": 60, "grammar": 65, "vocab": 70, "fluency": 60},
			},
			"level": user_level,
		}

	prompt = [
		{"role": "system", "content": SYSTEM_PROMPT},
		{"role": "user", "content": f"User (level: {user_level}) said: {transcript}"},
	]

	def _sync_call():
		resp = openai.ChatCompletion.create(model="gpt-4o-mini", messages=prompt, temperature=0.6, max_tokens=400)
		# SDK returns dict-like
		choices = resp.get('choices', [])
		if not choices:
			return None
		return choices[0]['message']['content']

	content = await asyncio.to_thread(_sync_call)
	# Expect model to return either plain text or JSON. Try to parse JSON.
	import json

	try:
		parsed = json.loads(content)
		return parsed
	except Exception:
		# Wrap plain text reply into structure
		return {
			"replyText": content,
			"feedback": {"corrected": None, "explanation": None, "practice": None, "scores": {}},
			"level": user_level,
		}


async def evaluate_onboarding_results(payload: Dict[str, Any]) -> Dict[str, Any]:
	"""Produce scores and CEFR level from onboarding payload using GPT.

	payload contains transcripts and grammar answers.
	"""
	description = f"Onboarding data: {payload}"
	if not OPENAI_API_KEY:
		# simple heuristic mock
		scores = {"pronunciation_score": 65, "grammar_score": 70, "vocabulary_score": 68, "fluency_score": 64}
		level = "B1"
		weaknesses = [k for k, v in scores.items() if v < 70]
		return {**scores, "level": level, "weaknesses": weaknesses}

	messages = [
		{"role": "system", "content": "You are an expert CEFR rater. Return a JSON with pronunciation_score, grammar_score, vocabulary_score, fluency_score (0-100), level (A1..C2), weaknesses (list)."},
		{"role": "user", "content": description},
	]

	def _sync_eval():
		r = openai.ChatCompletion.create(model='gpt-4o-mini', messages=messages, temperature=0.0, max_tokens=200)
		return r['choices'][0]['message']['content']

	reply = await asyncio.to_thread(_sync_eval)
	import json
	try:
		return json.loads(reply)
	except Exception:
		# fallback
		return {"pronunciation_score": 60, "grammar_score": 60, "vocabulary_score": 60, "fluency_score": 60, "level": "B1", "weaknesses": ["pronunciation"]}


async def generate_course_for_level(level: str) -> Dict[str, Any]:
	"""Generate a multi-week personalized course syllabus for a CEFR level.

	Returns a JSON-like dict.
	"""
	if not OPENAI_API_KEY:
		return {"level": level, "modules": [{"title": "Everyday Conversations", "lessons": ["Greetings", "Ordering food"]}]}

	prompt = [
		{"role": "system", "content": "You are a curriculum designer for English speaking courses. Output JSON describing a 6-week module list tailored to the given CEFR level."},
		{"role": "user", "content": f"Create a personalized 6-week speaking course for level {level}. Include modules, lessons, objectives, and suggested daily drills."},
	]

	def _sync_course():
		r = openai.ChatCompletion.create(model='gpt-4o-mini', messages=prompt, temperature=0.7, max_tokens=800)
		return r['choices'][0]['message']['content']

	content = await asyncio.to_thread(_sync_course)
	import json
	try:
		return json.loads(content)
	except Exception:
		return {"level": level, "raw": content}
