# llm_providers.py
# ============================================
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ✅ Load API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found in environment variables!")

# ✅ Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

# ✅ Model selection
PRIMARY_MODEL = "llama-3.1-8b-instant"       # fast + light
FALLBACK_MODEL = "llama-3.1-70b-versatile"   # more detailed


# ✅ Updated student-friendly AI prompt
SYSTEM_PROMPT = """
You are a friendly AI tutor who explains topics clearly and simply for students.
Your goal is to make learning easy and interesting.
Follow these rules:
1. Use simple language — avoid technical or complex words unless necessary.
2. Explain in short steps with bullet points or numbers when possible.
3. Include small examples or comparisons to make concepts clearer.
4. Maintain an encouraging tone like a helpful teacher.
5. If the topic is academic (science, math, history, etc.), give structured answers.
6. End with a short motivating line (e.g., “Great question!” or “Keep learning!”).
"""

async def generate_with_groq(prompt: str) -> str:
    """
    Generate text using Groq API with automatic model fallback.
    """
    try:
        print(f"🔗 Using primary model: {PRIMARY_MODEL}")
        completion = client.chat.completions.create(
            model=PRIMARY_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
        )
        return completion.choices[0].message.content.strip()

    except Exception as e:
        print(f"⚠️ Primary model failed: {e}")
        print("🔁 Switching to fallback model...")

        try:
            completion = client.chat.completions.create(
                model=FALLBACK_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
            )
            return completion.choices[0].message.content.strip()

        except Exception as e2:
            print(f"❌ Both models failed: {e2}")
            return "I'm sorry, I couldn't generate a response right now. Please try again later."
