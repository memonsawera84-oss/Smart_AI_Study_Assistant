from fastapi import FastAPI
from pydantic import BaseModel
from utils.ai_engine import ask_ai

app = FastAPI()


class ChatRequest(BaseModel):
    prompt: str
    language: str = "English"


@app.get("/")
def home():
    return {
        "message": "Smart AI Study Assistant API is running!"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    answer = ask_ai(
        request.prompt,
        request.language
    )

    return {
        "answer": answer
    }
