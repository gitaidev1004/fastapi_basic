from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.conversation import Conversation, Message
from app.schemas.message_schema import ChatHistoryResponse, MessageResponse
from fastapi import Response

router = APIRouter()

@router.get("/history/{user_id}", response_model=list)
def get_chat_history(user_id: str, db: Session = Depends(get_db)):
    conversations = db.query(Conversation).filter_by(user_id=user_id).all()
    history = []
    for conv in conversations:
        messages = db.query(Message).filter_by(conversation_id=conv.id).order_by(Message.timestamp).all()
        history.append({
            "conversation_id": str(conv.id),
            "messages": [{"role": m.role, "content": m.content, "timestamp": m.timestamp.isoformat()} for m in messages]
        })
    return history
