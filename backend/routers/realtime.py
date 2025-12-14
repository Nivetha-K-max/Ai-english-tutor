from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, HTTPException
from fastapi.responses import JSONResponse
import json
import os
from typing import Any, Dict


router = APIRouter()


# Existing simple websocket bridge (transcripts -> tutor responses)


@router.websocket('/ws')
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            data = await ws.receive_text()
            msg = json.loads(data)
            if msg.get('type') == 'transcript':
                transcript = msg.get('text', '')
                level = msg.get('level', 'B1')
                # Lazy import gpt_service and tts to avoid heavy imports at module load
                try:
                    from services.gpt_service import get_tutor_response
                    from services.tts_service import synthesize_text_to_speech

                    res = await get_tutor_response(transcript, user_level=level)
                    try:
                        audio_path = synthesize_text_to_speech(res.get('replyText', ''))
                    except Exception:
                        audio_path = None
                except Exception as e:
                    res = {"replyText": "(mock) I heard you.", "feedback": {}, "level": level}
                    audio_path = None
                out = {'type': 'tutor_response', 'payload': res, 'audio': audio_path}
                await ws.send_text(json.dumps(out))
            else:
                await ws.send_text(json.dumps({'type': 'error', 'message': 'unknown message type'}))
    except WebSocketDisconnect:
        return


# New: Create ephemeral OpenAI Realtime session and return client_secret + session info
@router.post('/session')
async def create_realtime_session():
    """Create an ephemeral OpenAI Realtime session and return client_secret and session metadata.

    The frontend uses the returned `client_secret.value` as a Bearer token when establishing a direct
    WebRTC connection to the OpenAI Realtime endpoint. Requires BACKEND `OPENAI_API_KEY` set.
    """
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    if not OPENAI_API_KEY:
        raise HTTPException(status_code=400, detail='OPENAI_API_KEY not configured on server')

    # Recommended model for realtime audio interaction
    model = os.getenv('OPENAI_REALTIME_MODEL', 'gpt-4o-realtime-preview')

    url = 'https://api.openai.com/v1/realtime/sessions'
    payload = {
        'model': model,
        # optional session settings (voice, capabilities)
        'voice': 'alloy',
    }

    headers = {'Authorization': f'Bearer {OPENAI_API_KEY}', 'Content-Type': 'application/json'}
    # Lazy import httpx to avoid import-time issues on some platforms
    try:
        import httpx
        async with httpx.AsyncClient(timeout=30.0) as client:
            r = await client.post(url, headers=headers, json=payload)
            if r.status_code >= 400:
                return JSONResponse(status_code=500, content={'error': 'OpenAI session creation failed', 'details': r.text})
            return JSONResponse(status_code=200, content=r.json())
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': 'failed to call OpenAI', 'detail': str(e)})
