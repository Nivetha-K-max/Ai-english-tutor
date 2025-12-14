# AI English Tutor - Backend

## Overview

This FastAPI backend provides:
- JWT auth (signup/login)
- Audio upload endpoint (/api/speech/upload) that transcribes audio using OpenAI Whisper (if configured)
- WebSocket endpoint for tutor interactions (/api/realtime/ws)
- Onboarding evaluation (/api/onboarding/submit)

## Environment

Create a `.env` in `backend/` with:

```
MONGO_URI=mongodb://localhost:27017
JWT_SECRET=your_jwt_secret_here
OPENAI_API_KEY=sk-...   # optional but required for real ASR and LLM behavior
```

## Run locally

Install dependencies (create venv first):

Development (install dev requirements):

```powershell
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```

Production (use pinned production requirements inside container or on Linux):

```bash
python -m pip install -r requirements-prod.txt
gunicorn -k uvicorn.workers.UvicornWorker main:app -b 0.0.0.0:8000 -w 4
```

## Important endpoints

- `POST /api/auth/signup` — body: {name,email,password}
- `POST /api/auth/login` — body: {email,password}
- `POST /api/speech/upload` — multipart file upload; returns transcript
- `WS  /api/realtime/ws` — websocket for tutor exchange (send JSON {type:'transcript', text:'...'})
- `POST /api/onboarding/submit` — submit onboarding transcripts and get scores + generated course
