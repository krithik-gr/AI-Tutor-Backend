# memory.py 
# ============================================
from typing import Dict, List

# In-memory conversation storage
conversations: Dict[str, List[Dict[str, str]]] = {}

def add_turn(conversation_id: str, user_message: str, bot_response: str):
    """Add a conversation turn to memory."""
    if conversation_id not in conversations:
        conversations[conversation_id] = []
    
    conversations[conversation_id].append({
        "user": user_message,
        "bot": bot_response
    })
    
    # Keep only last 10 turns to prevent memory overflow
    if len(conversations[conversation_id]) > 10:
        conversations[conversation_id] = conversations[conversation_id][-10:]

def get_context(conversation_id: str) -> str:
    """Get conversation history as context."""
    if conversation_id not in conversations:
        return ""
    
    history = conversations[conversation_id]
    context_parts = []
    
    for turn in history:
        context_parts.append(f"User: {turn['user']}")
        context_parts.append(f"Assistant: {turn['bot']}")
    
    return "\n".join(context_parts)

def clear_conversation(conversation_id: str):
    """Clear a specific conversation."""
    if conversation_id in conversations:
        del conversations[conversation_id]

