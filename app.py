import os
import uuid
from fastapi import FastAPI, Header, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from detector import detect_voice
from config import API_KEY, SUPPORTED_LANGS

app = FastAPI()

# Allow cross-origin requests for your frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to your frontend domain in production
    allow_methods=["*"],
    allow_headers=["*"],
)


def save_audio_bytes(data: bytes) -> str:
    """Save raw bytes to temp MP3 file"""
    os.makedirs("temp", exist_ok=True)
    path = f"temp/{uuid.uuid4()}.mp3"
    with open(path, "wb") as f:
        f.write(data)
    if os.path.getsize(path) < 1000:
        raise Exception("Audio file too small or corrupted")
    return path


# -------------------------
# JSON Base64 API
# -------------------------
@app.post("/api/voice-detection")
async def voice_base64(req: dict, x_api_key: str = Header(None)):

    if x_api_key != API_KEY:
        return {"status": "error", "message": "Invalid API key"}

    # Validate input
    lang = req.get("language")
    if lang not in SUPPORTED_LANGS:
        return {"status": "error", "message": "Unsupported language"}

    if req.get("audioFormat") != "mp3":
        return {"status": "error", "message": "Only mp3 format allowed"}

    audio_b64 = req.get("audioBase64")
    if not audio_b64:
        return {"status": "error", "message": "audioBase64 field required"}

    if len(audio_b64) > 2_000_000:
        return {"status": "error", "message": "Audio size exceeds limit"}

    try:
        import base64
        audio_bytes = base64.b64decode(audio_b64)
        path = save_audio_bytes(audio_bytes)

        label, conf, reason = detect_voice(path)
        return {
            "status": "success",
            "language": lang,
            "classification": label,
            "confidenceScore": conf,
            "explanation": reason
        }
    except Exception:
        return {"status": "error", "message": "Invalid or corrupted audio file"}


# -------------------------
# Browser File Upload API
# -------------------------
@app.post("/api/voice-upload")
async def voice_upload(
    language: str = Form(...),
    audio: UploadFile = File(...),
    x_api_key: str = Header(None)
):
    if x_api_key != API_KEY:
        return {"status": "error", "message": "Invalid API key"}

    if language not in SUPPORTED_LANGS:
        return {"status": "error", "message": "Unsupported language"}

    if audio.content_type != "audio/mpeg":
        return {"status": "error", "message": "Only MP3 allowed"}

    try:
        audio_bytes = await audio.read()
        path = save_audio_bytes(audio_bytes)

        label, conf, reason = detect_voice(path)
        return {
            "status": "success",
            "language": language,
            "classification": label,
            "confidenceScore": conf,
            "explanation": reason
        }
    except Exception:
        return {"status": "error", "message": "Invalid or corrupted audio file"}
