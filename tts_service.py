# tts_service.py (Create this if missing)
# ============================================
import os
from gtts import gTTS
import hashlib

def synthesize_tts(text: str, emotion: str = "neutral") -> str:
    """
    Generate speech from text using gTTS.
    
    Args:
        text: The text to convert to speech
        emotion: Emotion label (currently not used by gTTS)
        
    Returns:
        Path to the generated audio file
    """
    try:
        # Create output directory
        os.makedirs("tts_outputs", exist_ok=True)
        
        # Generate unique filename based on text hash
        text_hash = hashlib.md5(text.encode()).hexdigest()[:10]
        filename = f"speech_{text_hash}.mp3"
        filepath = os.path.join("tts_outputs", filename)
        
        # Check if file already exists
        if os.path.exists(filepath):
            print(f"♻️ Using cached audio: {filename}")
            return filename
        
        # Generate speech
        print(f"🔊 Generating TTS for text: {text[:50]}...")
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(filepath)
        
        print(f"✅ Audio saved: {filename}")
        return filename
        
    except Exception as e:
        print(f"❌ TTS Error: {e}")
        return None
