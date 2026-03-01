from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from src.adapters.ai.cohere_gateway import CohereGateway
from src.adapters.api.schemas import SendMessageRequest
from src.adapters.persistence.json_repository import JsonConversationRepository
from src.application.chat_service import ChatService, ConversationNotFoundError

repository = JsonConversationRepository()
model_gateway = CohereGateway()
service = ChatService(repository=repository, model=model_gateway)

app = FastAPI(title="Hexagonal Chatbot")
app.mount("/static", StaticFiles(directory="src/adapters/ui"), name="static")


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    with open("src/adapters/ui/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())


@app.post("/conversations")
def create_conversation() -> dict:
    return service.create_conversation()


@app.post("/conversations/{conversation_id}/messages")
def send_message(conversation_id: str, payload: SendMessageRequest) -> dict:
    try:
        return service.send_message(conversation_id, payload.content)
    except ConversationNotFoundError:
        raise HTTPException(status_code=404, detail="Conversation not found")


@app.get("/conversations/{conversation_id}")
def get_history(conversation_id: str) -> dict:
    try:
        return service.get_history(conversation_id)
    except ConversationNotFoundError:
        raise HTTPException(status_code=404, detail="Conversation not found")


@app.get("/conversations")
def list_conversations() -> list:
    return service.list_conversations()


@app.delete("/conversations/{conversation_id}")
def reset_conversation(conversation_id: str) -> dict:
    try:
        return service.reset_conversation(conversation_id)
    except ConversationNotFoundError:
        raise HTTPException(status_code=404, detail="Conversation not found")
