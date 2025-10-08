# emotion.py 
# ============================================
import re

def detect_emotion(text: str) -> str:
    """
    Simple emotion detection based on keywords.
    
    Args:
        text: The text to analyze
        
    Returns:
        Emotion label: 'happy', 'sad', 'neutral', 'excited', 'empathetic'
    """
    text_lower = text.lower()
    
    # Excited/Happy patterns
    if any(word in text_lower for word in ['great', 'excellent', 'wonderful', 'amazing', 'fantastic', '!!']):
        return 'excited'
    
    if any(word in text_lower for word in ['happy', 'glad', 'joy', 'smile', '😊', '🎉']):
        return 'happy'
    
    # Empathetic/Supportive patterns
    if any(word in text_lower for word in ['understand', 'sorry', 'difficult', 'challenge', 'help you']):
        return 'empathetic'
    
    # Sad patterns
    if any(word in text_lower for word in ['sad', 'unfortunately', 'disappointed', 'sorry to hear']):
        return 'sad'
    
    # Default
    return 'neutral'

