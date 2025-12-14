import os
import asyncio
from typing import Optional

import openai


openai_api_key = os.getenv('OPENAI_API_KEY')
if openai_api_key:
	openai.api_key = openai_api_key


async def transcribe_file(path: str) -> str:
	"""Transcribe an audio file using OpenAI Whisper (requires OPENAI_API_KEY).

	Falls back to a simple file-name-based placeholder if the key is missing.
	"""
	if not openai_api_key:
		await asyncio.sleep(0.05)
		return f"(FAKE TRANSCRIPT) Transcribed content for {os.path.basename(path)}"

	def _sync_transcribe():
		with open(path, 'rb') as f:
			resp = openai.Audio.transcriptions.create(model='gpt-4o-mini-transcribe', file=f)
		# Some SDK versions return text in different keys
		return resp.get('text') if isinstance(resp, dict) else getattr(resp, 'text', '')

	text = await asyncio.to_thread(_sync_transcribe)
	return text or ''