from typing import List

from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import create_openai_client, run_assistant

app = FastAPI()
client = create_openai_client()

class ChatRequest(BaseModel):
    message: str
    history: List[dict] = []
    timezone: str = "America/Los_Angeles"

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    messages = request.history + [{"role": "user", "content": request.message}]
    response = run_assistant(
        client=client, 
        messages=messages, 
        user_timezone=request.timezone
    ) 
    return {"response": response}


