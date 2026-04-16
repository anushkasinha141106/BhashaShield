import librosa
import numpy as np

def extract_audio_features(audio_path: str) -> dict:
    y, sr = librosa.load(audio_path, sr=None)
    
    # Speech rate (syllables per second proxy)
    rms = librosa.feature.rms(y=y)[0]
    speaking_rate = np.mean(rms > 0.02) * sr / 512
    
    # Pitch (fundamental frequency)
    f0, _, _ = librosa.pyin(y, fmin=50, fmax=400)
    pitch_mean = np.nanmean(f0) if f0 is not None else 0
    pitch_std = np.nanstd(f0) if f0 is not None else 0
    
    # Elevated pitch + fast speech = stress/urgency indicators
    stress_score = 0
    if pitch_mean > 200: stress_score += 5    # high pitch
    if pitch_std > 50:   stress_score += 3    # erratic pitch
    if speaking_rate > 4: stress_score += 2   # fast speech
    
    return {"audio_score": min(10, stress_score), "pitch_mean": round(pitch_mean, 1)}

