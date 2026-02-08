from fastapi import FastAPI
from ai.chat import chat

app = FastAPI()

@app.post("/chat")
def chat_endpoint(payload: dict):
    message = payload.get("message", "")
    reply = chat(message)
    return {"reply": reply}
