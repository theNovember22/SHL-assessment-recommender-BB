from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from chain import generate_response
from models import ChatRequest, ChatResponse


app = FastAPI(
    title="SHL Assessment Recommendation API",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/health")
def health():
    return {
        "status": "ok",
    }


@app.get("/")
async def read_index(request: Request):
    return FileResponse('index.html', media_type='text/html')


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
