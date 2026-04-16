import streamlit as st
import asyncio
import sys
import os

sys.path.append('backend')
from dotenv import load_dotenv
load_dotenv('backend/.env')

from stt import transcribe_audio
from fraud_detector import analyze_text
from llm_analysis import analyze_with_llm

st.set_page_config(page_title="BhashaShield", page_icon="🛡️")
st.title("🛡️ BhashaShield")
st.caption("Advanced Multi-Signal Voice Fraud Detection")

audio_file = st.file_uploader("Upload audio file", type=["mp3", "wav", "m4a"])

if audio_file and st.button("Run Analysis"):
    with st.spinner("🎙️ Transcribing audio..."):
        audio_bytes = audio_file.read()
        result = asyncio.run(transcribe_audio(audio_bytes))
        
        if "error" in result:
            st.error(f"❌ API Error: {result['error']}")
            st.stop()
        
        transcript = result.get("transcript", "")
        
        if not transcript:
            st.error("❌ No transcript found. Check API response:")
            st.json(result)
            st.stop()
    
    st.subheader("📝 Transcript")
    st.write(transcript)
    
    with st.spinner("🔍 Analyzing for fraud signals..."):
        nlp = analyze_text(transcript)
        llm = asyncio.run(analyze_with_llm(transcript))
    
    # SIMPLE DIRECT SCORING
    kw = nlp.get("keyword_score", 0)
    pat = nlp.get("pattern_score", 0)
    phr = nlp.get("phrase_score", 0)
    llm_prob = llm.get("fraud_probability", 50)
    
    raw_score = kw + pat + phr + (llm_prob // 4)
    score = min(100, raw_score)
    
    if score >= 80:
        level = "CRITICAL"
    elif score >= 60:
        level = "HIGH"
    elif score >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"
    
    col1, col2 = st.columns(2)
    col1.metric("Risk Score", f"{score}/100")
    col2.metric("Fraud Type", llm.get("fraud_type", "unknown"))
    
    if level == "CRITICAL":
        st.error("🚨 CRITICAL FRAUD DETECTED — Do not share any information!")
    elif level == "HIGH":
        st.warning("⚠️ HIGH RISK — Suspicious call detected")
    elif level == "MEDIUM":
        st.info("ℹ️ MEDIUM RISK — Proceed with caution")
    else:
        st.success("✅ LOW RISK — Call appears legitimate")
    
    st.subheader("🔎 Detection Details")
    
    col3, col4, col5 = st.columns(3)
    col3.metric("Keyword Score", f"{kw}/25")
    col4.metric("Pattern Score", f"{pat}/20")
    col5.metric("Phrase Score", f"{phr}/20")
    
    st.subheader("🏷️ Keywords Found")
    if nlp.get("found_keywords"):
        st.write(", ".join(nlp["found_keywords"]))
    else:
        st.write("No fraud keywords detected")
    
    if llm.get("reasoning"):
        st.subheader("🤖 AI Analysis")
        st.write(llm["reasoning"])