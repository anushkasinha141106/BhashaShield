import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if GROQ_API_KEY:
    groq_client = Groq(api_key=GROQ_API_KEY)
else:
    groq_client = None

FRAUD_PROMPT = """You are an expert fraud call detector specializing in Indian phone scams.
Analyze this call transcript (may be Hindi, English, or Hinglish code-mix).

Transcript:
{transcript}

Respond ONLY with valid JSON:
{{
  "fraud_probability": 0-100,
  "fraud_type": "bank_impersonation|kyc_scam|arrest_threat|investment_scam|none",
  "key_red_flags": ["flag1", "flag2"],
  "confidence": "high|medium|low",
  "reasoning": "one sentence"
}}"""

async def analyze_with_llm(transcript: str) -> dict:
    if not groq_client:
        return {
            "fraud_probability": 75,
            "fraud_type": "llm_disabled",
            "key_red_flags": ["LLM analysis unavailable"],
            "confidence": "medium",
            "reasoning": "Groq API key not configured"
        }
    
    try:
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": FRAUD_PROMPT.format(transcript=transcript)}],
            temperature=0.1,
            max_tokens=300,
            response_format={"type": "json_object"}
        )
        import json
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {
            "fraud_probability": 75,
            "fraud_type": "error",
            "key_red_flags": [str(e)[:50]],
            "confidence": "low",
            "reasoning": "LLM call failed"
        }