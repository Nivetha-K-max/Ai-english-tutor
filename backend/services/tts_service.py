import os
import tempfile
from typing import Optional

import openai

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
if OPENAI_API_KEY:
	openai.api_key = OPENAI_API_KEY


def synthesize_text_to_speech(text: str, voice: str = 'alloy') -> Optional[str]:
	"""Synthesize text to speech using OpenAI's TTS if available.

	Returns local path to generated audio or None if not available.
	"""
	if not OPENAI_API_KEY:
		return None

	# Try to use the audio.speech endpoint if available in SDK
	try:
		out_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
		# Some SDKs provide openai.audio.speech.create
		if hasattr(openai, 'audio') and hasattr(openai.audio, 'speech'):
			resp = openai.audio.speech.create(model='gpt-4o-mini-tts', voice=voice, input=text)
			# resp is a file-like bytes object in some SDKs
			with open(out_file.name, 'wb') as f:
				f.write(resp)
			return out_file.name
		# Fallback: ask chat completion to return phonetic hints (not TTS)
		return None
	except Exception:
		return None