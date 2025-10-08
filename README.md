🧠 AI Tutor Backend

An intelligent AI Assistant Tutor Backend that allows users to ask educational questions, get AI-generated explanations, emotional insights, voice output, and source references — all through an easy-to-use API.

🚀 Features

🗣️ Ask Questions: Send text queries and receive AI-powered, well-structured answers.

🔊 Text-to-Speech (TTS): Converts responses into natural-sounding speech.

🎤 Voice Input: Accepts recorded voice/audio chunks and transcribes them into text.

😄 Emotion Detection: Detects emotional tone in the AI’s responses.

📚 Source References: Returns relevant sources for transparency.

⚙️ Interactive Swagger UI: Explore and test all endpoints easily.


| Category               | Technology                               |
| ---------------------- | ---------------------------------------- |
| **Backend Framework**  | FastAPI / Flask                          |
| **AI Model**           | OpenAI GPT / Gemini API (configurable)   |
| **Speech Processing**  | Google TTS / pyttsx3 / gTTS              |
| **Audio Handling**     | `pydub`, `wave`, `base64`                |
| **Environment Config** | `python-dotenv`                          |
| **API Docs**           | Swagger UI (FastAPI) or Flasgger (Flask) |


📂 Folder Structure
AI-Tutor-Backend/
│
├── app.py                 # Main API file
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (API keys)
├── audio/                 # Folder for saved audio files
├── utils/                 # Helper functions (TTS, transcription, etc.)
├── static/ or templates/  # (Optional) for Swagger UI
└── README.md              # Project documentation


⚙️ Installation & Setup
1️⃣ Clone the Repository

git clone https://github.com/yourusername/ai-tutor-backend.git
cd ai-tutor-backend


2️⃣ Create and Activate Virtual Environment

python -m venv venv
venv\Scripts\activate    # On Windows
# OR
source venv/bin/activate # On Mac/Linux


4️⃣ Create .env File
OPENAI_API_KEY=your_openai_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here


The server will start at 👉 http://localhost:8000


🧩 API Endpoints
1️⃣ /ask → Ask a Question

Method: POST
Description: Send a question and receive an AI-generated answer.

Request Example:
{
  "question": "Explain photosynthesis simply."
}


Response Example:
{
  "answer": "Photosynthesis is the process where plants use sunlight to make food...",
  "emotion": "neutral",
  "sources": ["https://www.britannica.com/science/photosynthesis"]
}


2️⃣ /speak → Text-to-Speech

Method: POST
Description: Converts given text to speech and returns the audio file path.

Request:
{
  "text": "Hello, how can I help you today?"
}


Response:
{
  "audio_file": "audio/response_172841.mp3"
}

3️⃣ /audio_chunk → Audio Input

Method: POST
Description: Accepts audio (base64 encoded) and processes it into text.

Request:
{
  "audio_base64": "UklGRu4AAABXQVZFZm10IBAAAAABAAEAQB8AAIA..."
}


Response:
{
  "transcription": "What is artificial intelligence?"
}

🔉 Example Audio Folder

All generated TTS files are saved in:

/audio/


and served via:

http://localhost:8000/audio/<filename>.mp3


