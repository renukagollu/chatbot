"""
FastAPI application entrypoint.
"""

from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse
from app.services.chatbot_service import ChatbotService

app = FastAPI(title="Simple Chatbot API")

chatbot_service = ChatbotService()


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    """
    Chat endpoint.

    Accepts user message and returns chatbot reply.
    """
    reply = chatbot_service.get_response(request.message)
    return ChatResponse(reply=reply)