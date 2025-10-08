# rag_pipeline.py
# ============================================
from llm_providers import generate_with_groq  # changed here
from vectorstore import VectorStore
from emotion import detect_emotion

class RAGPipeline:
    """Retrieval-Augmented Generation pipeline using Groq."""

    def __init__(self, store: VectorStore):
        self.store = store

    async def answer(self, question: str, top_k: int = 5) -> dict:
        try:
            docs = self.store.search(question, top_k)
            if docs:
                context = "\n".join([d.get("text", "") for d in docs])
                prompt = (
                    f"Use the context below to answer helpfully.\n\n"
                    f"Context:\n{context}\n\n"
                    f"Question: {question}\n\n"
                    "Answer in simple, clear terms."
                )
            else:
                print("⚠️ No documents found in vector store. Generating answer without context.")
                prompt = f"Question: {question}\nAnswer clearly and simply as a tutor."

            answer = await generate_with_groq(prompt)
            emotion = detect_emotion(answer)
            return {
                "answer": answer,
                "emotion": emotion,
                "sources": [d.get("source", "Unknown") for d in docs] if docs else [],
            }
        except Exception as e:
            print(f"❌ Error in RAG pipeline: {e}")
            return {
                "answer": "I encountered an error processing your question.",
                "emotion": "neutral",
                "sources": []
            }
