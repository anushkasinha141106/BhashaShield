import httpx
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

async def transcribe_audio(audio_bytes: bytes, language_code: str = "hi-IN") -> dict:
    if not SARVAM_API_KEY:
        return {"error": "API Key missing in .env file", "transcript": ""}

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            "https://api.sarvam.ai/speech-to-text",
            headers={"api-subscription-key": SARVAM_API_KEY},
            files={"file": ("audio.wav", audio_bytes, "audio/wav")},
            data={
                "model": "saarika:v2.5",
                "language_code": language_code,
                "with_timestamps": "false"
            }
        )
    
    try:
        data = response.json()
        if "transcript" not in data:
            if "text" in data:
                data["transcript"] = data["text"]
            else:
                data["transcript"] = ""
        return data
    except Exception as e:
        return {"error": f"JSON Decode Error: {str(e)}", "transcript": ""}