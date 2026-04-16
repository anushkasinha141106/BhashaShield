HINDI_FRAUD_KEYWORDS = {
    "urgency": [
        # Devanagari (what Sarvam actually returns)
        "अभी", "तुरंत", "जल्दी", "देर मत करो", "आखिरी चेतावनी",
        "10 मिनट", "5 मिनट", "तत्काल", "फौरन",
        # Romanized (backup)
        "abhi", "turant", "jaldi", "aakhri chetavni",
        # English-Hindi mix
        "10 minute", "5 minute", "last warning"
    ],
    "authority": [
        # Devanagari
        "स्टेट बैंक", "आरबीआई", "पुलिस", "सरकार", "साइबर सेल",
        "इनकम टैक्स", "सीबीआई", "बैंक", "आधिकारिक",
        # Romanized
        "state bank", "RBI", "police", "sarkar", "bank se",
        "income tax", "CBI", "cyber cell", "officer"
    ],
    "financial": [
        # Devanagari
        "खाता", "ओटीपी", "डेबिट कार्ड", "सीवीवी", "पिन", "यूपीआई",
        "आईएफएससी", "बैंक अकाउंट", "पैन कार्ड", "आधार",
        "खाता बंद", "सस्पेंड", "ब्लॉक",
        # Romanized  
        "OTP", "CVV", "PIN", "debit card", "account number",
        "khata", "UPI", "IFSC", "pan card", "aadhaar"
    ],
    "threat": [
        # Devanagari
        "गिरफ्तार", "जेल", "एफआईआर", "कानूनी कार्रवाई", "अरेस्ट",
        "केस", "वारंट", "कोर्ट",
        # Romanized
        "giraftaar", "jail", "FIR", "arrest", "legal action",
        "case", "warrant", "court"
    ],
    "secrecy": [
        # Devanagari
        "किसी को मत बताना", "गुप्त", "सीक्रेट", "परिवार को मत बताओ",
        # Romanized
        "kisi ko mat batana", "secret", "don't tell", "mat batao"
    ],
    "scam_phrases": [
        # Full phrase matching
        "suspicious activity", "suspicious एक्टिविटी",
        "account suspended", "खाता suspend",
        "immediate action", "तत्काल कार्रवाई",
        "verify your details", "डिटेल्स verify"
    ]
}