import base64, whisper, os, socketio
from fastapi import FastAPI

model = whisper.load_model("base")
sio = socketio.AsyncServer(async_mode="asgi", cors_allowed_origins="*")
app = FastAPI()
socket_app = socketio.ASGIApp(sio, app)

@sio.event
async def connect(sid, environ):
    print("Client connected:", sid)

@sio.event
async def audio_chunk(sid, data):
    """Receive audio in base64 and return transcript"""
    audio_bytes = base64.b64decode(data["audio_base64"])
    tmp = f"/tmp/{sid}.wav"
    with open(tmp, "ab") as f:
        f.write(audio_bytes)
    result = model.transcribe(tmp)
    await sio.emit("transcript", {"text": result["text"]}, to=sid)

@sio.event
async def disconnect(sid):
    print("Client disconnected:", sid)
