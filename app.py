# app.py 
# ============================================
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from schemas import QueryRequest, ChatRequest, AnswerResponse
from vectorstore import VectorStore
from rag_pipeline import RAGPipeline
from memory import add_turn, get_context
from tts_service import synthesize_tts

import requests

# ✅ Load environment variables
load_dotenv()

# ✅ Initialize FastAPI app
app = FastAPI(
    title="AI Tutor Backend", 
    version="1.1.0",
    description="An intelligent tutoring system with RAG, fallback AI, and TTS capabilities"
)

# ✅ Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Initialize VectorStore and RAG pipeline
vs = VectorStore()
rag = RAGPipeline(vs)

# ------------------- HELPER FUNCTION -------------------

def use_fallback_model(prompt: str) -> str:
    """
    Uses a free AI API (like Hugging Face or OpenAI fallback) when Gemini quota is exceeded.
    """
    print("⚠️ Using fallback model (Hugging Face)...")

    try:
        response = requests.post(
            "https://api-inference.huggingface.co/models/gpt2",
            headers={"Authorization": f"Bearer {os.getenv('HF_API_KEY', '')}"},
            json={"inputs": prompt},
            timeout=30
        )
        if response.status_code == 200:
            data = response.json()
            return data[0]["generated_text"][:800]
        else:
            print("❌ Fallback model failed:", response.text)
            return "I'm sorry, but I cannot process your request at this time."
    except Exception as e:
        print("❌ Fallback error:", e)
        return "I'm having trouble generating a response right now."

# ------------------- ROUTES -------------------

@app.get("/")
async def root():
    return {
        "status": "ok", 
        "message": "AI Tutor Backend is running with fallback support",
        "version": "1.1.0"
    }


@app.post("/query", response_model=AnswerResponse)
async def query(req: QueryRequest):
    try:
        print(f"📝 Query received: {req.question[:50]}...")
        try:
            res = await rag.answer(req.question, top_k=req.top_k)
        except Exception as e:
            print(f"⚠️ Gemini error, switching to fallback: {e}")
            fallback_answer = use_fallback_model(req.question)
            res = {"answer": fallback_answer, "sources": [], "emotion": "neutral"}
        
        return AnswerResponse(
            answer=res.get("answer", ""),
            sources=res.get("sources", []),
            emotion=res.get("emotion", "neutral")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@app.post("/chat", response_model=AnswerResponse)
async def chat(req: ChatRequest):
    try:
        cid = req.conversation_id or "default"
        print(f"💬 Chat message received (conversation: {cid}): {req.message[:50]}...")
        context = get_context(cid)
        try:
            res = await rag.answer(req.message, top_k=req.top_k)
        except Exception as e:
            print(f"⚠️ Gemini error, switching to fallback: {e}")
            fallback_answer = use_fallback_model(req.message)
            res = {"answer": fallback_answer, "sources": [], "emotion": "neutral"}
        
        add_turn(cid, req.message, res.get("answer", ""))
        return AnswerResponse(
            answer=res.get("answer", ""),
            sources=res.get("sources", []),
            emotion=res.get("emotion", "neutral")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")


@app.post("/speak")
async def speak(req: QueryRequest):
    try:
        print(f"🔊 Speak request received: {req.question[:50]}...")
        try:
            res = await rag.answer(req.question)
        except Exception as e:
            print(f"⚠️ Gemini error, switching to fallback: {e}")
            fallback_answer = use_fallback_model(req.question)
            res = {"answer": fallback_answer, "emotion": "neutral", "sources": []}
        
        audio_path = synthesize_tts(res.get("answer", ""))
        return {
            "answer": res.get("answer", ""),
            "emotion": res.get("emotion", "neutral"),
            "sources": res.get("sources", []),
            "audio_file": audio_path
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating speech: {str(e)}")


@app.get("/audio/{filename}")
async def get_audio(filename: str):
    filename = os.path.basename(filename)
    path = os.path.join("tts_outputs", filename)
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Audio file not found")
    return FileResponse(path, media_type="audio/mpeg")

# ------------------- STARTUP / SHUTDOWN -------------------

@app.on_event("startup")
async def startup_event():
    print("\n" + "="*50)
    print("🚀 Starting AI Tutor Backend (with fallback)")
    print("="*50)
    os.makedirs("tts_outputs", exist_ok=True)

    gemini_key = os.getenv("GEMINI_API_KEY")
    hf_key = os.getenv("HF_API_KEY")

    if not gemini_key:
        print("⚠️ GEMINI_API_KEY not found in .env file!")
    else:
        print(f"✅ GEMINI_API_KEY loaded: {gemini_key[:10]}...")

    if not hf_key:
        print("⚠️ HF_API_KEY not found! Get a free key from https://huggingface.co/settings/tokens")
    else:
        print(f"✅ HF_API_KEY loaded: {hf_key[:10]}...")

    print("="*50 + "\n")


@app.on_event("shutdown")
async def shutdown_event():
    print("\n👋 Shutting down AI Tutor Backend...\n")


# ------------------- MAIN ENTRY -------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
