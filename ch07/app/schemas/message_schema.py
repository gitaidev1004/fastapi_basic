from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID

class MessageRequest(BaseModel):
    user_id: str
    content: str
    conversation_id: Optional[str] = None

class MessageResponse(BaseModel):
    conversation_id: Optional[str]
    role: str  # user / assistant
    content: str
    timestamp: datetime

class ChatHistoryResponse(BaseModel):
    conversation_id: str
    messages: List[MessageResponse]
