# System Architecture

Overview of the AI English Tutor platform.

## Components

- Frontend (Next.js App Router, TypeScript, Tailwind)
- Backend (FastAPI)
  - Auth (`/api/auth`)
  - Speech upload (`/api/speech/upload`) — stores audio and transcribes
  - WebSocket realtime (`/api/realtime/ws`) — exchange transcripts and tutor responses
  - Onboarding (`/api/onboarding`) — processes onboarding test and generates course
- Services
  - `gpt_service` — interfaces with OpenAI for evaluation, scoring, and content generation
  - `whisper_service` — transcribes audio using OpenAI Whisper
  - `tts_service` — attempts TTS via OpenAI if configured
- Database: MongoDB (users, sessions, lessons)

## Data flow (Onboarding)

1. Frontend records audio and uploads to `/api/speech/upload`.
2. Backend transcribes audio (Whisper/OpenAI) and stores a session fragment.
3. Frontend submits onboarding package to `/api/onboarding/submit`.
4. Backend calls `gpt_service.evaluate_onboarding_results`, which uses an LLM to return scores and a CEFR level.
5. Backend calls `gpt_service.generate_course_for_level` to build a personalized syllabus.

## Realtime WebRTC integration (OpenAI Realtime)

- Backend endpoint: `POST /api/realtime/session` — mints an ephemeral Realtime session by calling OpenAI's `/v1/realtime/sessions` and returns a `client_secret.value`.
- Frontend: calls `/api/realtime/session`, receives ephemeral key, creates `RTCPeerConnection`, gets microphone via `getUserMedia`, creates SDP offer, sends offer to OpenAI Realtime endpoint using ephemeral key as bearer token, sets remote answer SDP — media flows directly between browser and OpenAI realtime endpoint.
- Fallback: the backend also exposes a simple websocket bridge at `/api/realtime/ws` that accepts transcripts (text) and returns tutor responses (useful if direct WebRTC not possible).

Security and notes:
- Keep the main `OPENAI_API_KEY` server-side. The ephemeral key returned to the client has limited scope and TTL.
- Ensure HTTPS and WSS in production. For development use `localhost` with `http://` and `ws://`.
- For advanced production scenarios use TURN servers and robust SDP/ice handling.
