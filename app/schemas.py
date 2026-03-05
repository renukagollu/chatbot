"""
Request and response schemas for chatbot API.
"""

from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Incoming chat message."""
    message: str


class ChatResponse(BaseModel):
    """Chatbot reply."""
    reply: str