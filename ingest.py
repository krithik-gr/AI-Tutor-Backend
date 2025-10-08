# ingest.py
from vectorstore import VectorStore
from sentence_transformers import SentenceTransformer
import os, json

DATA_PATH = "data"

def load_documents():
    docs = []
    for filename in os.listdir(DATA_PATH):
        if filename.endswith(".txt"):
            with open(os.path.join(DATA_PATH, filename), "r", encoding="utf-8") as f:
                docs.append({"text": f.read(), "source": filename})
    return docs

if __name__ == "__main__":
    print("🔄 Loading documents...")
    documents = load_documents()
    print(f"Loaded {len(documents)} documents.")

    vs = VectorStore()
    vs.build_index(documents)
    print("✅ Vectorstore successfully built and saved!")
