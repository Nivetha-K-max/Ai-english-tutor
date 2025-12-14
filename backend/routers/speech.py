from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
import uuid
import os
from database.connection import sessions_col
from utils.jwt_handler import decode_access_token


router = APIRouter()


UPLOAD_DIR = os.path.join(os.getcwd(), 'uploads')
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post('/upload')
async def upload_audio(file: UploadFile = File(...), authorization: str | None = None):
    # Save uploaded audio
    file_id = str(uuid.uuid4())
    suffix = os.path.splitext(file.filename)[1] or '.webm'
    path = os.path.join(UPLOAD_DIR, f"{file_id}{suffix}")

    contents = await file.read()
    with open(path, 'wb') as f:
        f.write(contents)

    # Call ASR (Whisper/OpenAI) lazily to avoid heavy imports at module load
    try:
        from services.whisper_service import transcribe_file

        transcript = await transcribe_file(path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"ASR failed: {e}")

    # Store session fragment (lightweight)
    session_doc = {
        "_id": file_id,
        "filename": file.filename,
        "path": path,
        "transcript": transcript,
    }
    sessions_col.insert_one(session_doc)

    return {"transcript": transcript, "sessionId": file_id}
