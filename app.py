from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from chain import generate_response
from models import ChatRequest, ChatResponse
from ui import HOME_HTML


app = FastAPI(
    title="SHL Assessment Recommendation API",
    version="1.0.0",
)


@app.get("/health")
def health():
    return {
        "status": "ok",
    }


@app.get("/", response_class=HTMLResponse)
def home():
    return HOME_HTML


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    messages = [
        {
            "role": msg.role,
            "content": msg.content,
        }
        for msg in request.messages
    ]

    return generate_response(messages)
