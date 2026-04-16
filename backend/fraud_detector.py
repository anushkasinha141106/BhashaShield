import re
from collections import defaultdict

# ============== KEYWORDS DATABASE ==============
HINDI_FRAUD_KEYWORDS = {
    "urgency": [
        "अभी", "तुरंत", "जल्दी", "आखिरी", "वार्निंग", "मिनट",
        "abhi", "aakhri", "warning", "minute"
    ],
    "authority": [
        "स्टेट बैंक", "बैंक", "आरबीआई", "पुलिस",
        "state bank", "bank", "RBI"
    ],
    "financial": [
        "अकाउंट", "ओटीपी", "डेबिट कार्ड", "सीवीवी", "कार्ड नंबर",
        "सस्पेंड", "ब्लॉक",
        "account", "OTP", "otp", "CVV", "cvv", "debit card",
        "card number", "suspend", "suspended"
    ],
    "threat": [
        "अरेस्ट", "गिरफ्तार", "जेल", "एफआईआर",
        "arrest", "jail", "FIR"
    ],
    "secrecy": [
        "किसी को मत बताना", "मत बताना", "सीक्रेट",
        "mat batana", "don't tell", "secret"
    ],
    "scam_phrases": [
        "सस्पिशियस एक्टिविटी", "suspicious activity",
        "अकाउंट सस्पेंड", "account suspended"
    ]
}

ENGLISH_FRAUD_KEYWORDS = {
    "urgency": ["immediately", "right now", "act now", "within minutes", "final warning"],
    "authority": ["state bank", "RBI", "income tax department", "cyber cell", "CID"],
    "financial": ["debit card", "CVV", "PIN", "OTP", "account number", "IFSC"],
    "threat": ["arrest", "legal action", "FIR", "block", "suspend", "court"],
    "secrecy": ["don't tell", "keep this secret", "don't inform"]
}

# ============== ANALYSIS FUNCTION ==============
def analyze_text(transcript: str) -> dict:
    text_lower = transcript.lower()
    scores = defaultdict(int)
    found_keywords = []
    
    all_keywords = {**HINDI_FRAUD_KEYWORDS, **ENGLISH_FRAUD_KEYWORDS}
    
    for category, keywords in all_keywords.items():
        for kw in keywords:
            if (kw in transcript) or (kw.lower() in text_lower) or (kw in text_lower):
                scores[category] += 3
                found_keywords.append(f"{kw} [{category}]")
    
    urgency_patterns = [
        r'\d+\s*मिनट',
        r'आखिरी',
        r'वार्निंग',
        r'अरेस्ट',
        r'सस्पेंड',
        r'suspend',
        r'arrest',
        r'\d+\s*minute'
    ]
    pattern_hits = sum(1 for p in urgency_patterns if re.search(p, transcript, re.IGNORECASE))
    
    devanagari_pattern = re.compile(r'[\u0900-\u097F]+')
    has_hindi = bool(devanagari_pattern.search(transcript))
    
    keyword_score = min(25, sum(scores.values()) * 2)
    pattern_score = min(20, pattern_hits * 5)
    
    has_otp = any(w in transcript for w in ["ओटीपी", "OTP", "otp"])
    has_cvv = any(w in transcript for w in ["सीवीवी", "CVV", "cvv"])
    has_account = any(w in transcript for w in ["खाता", "अकाउंट", "account"])
    has_arrest = any(w in transcript for w in ["अरेस्ट", "arrest", "गिरफ्तार"])
    
    phrase_score = 0
    if has_otp and has_cvv:
        phrase_score += 10
    if has_arrest:
        phrase_score += 10
    phrase_score = min(20, phrase_score)
    
    return {
        "keyword_score": keyword_score,
        "pattern_score": pattern_score,
        "phrase_score": phrase_score,
        "found_keywords": found_keywords,
        "category_hits": dict(scores),
        "has_hindi": has_hindi
    }