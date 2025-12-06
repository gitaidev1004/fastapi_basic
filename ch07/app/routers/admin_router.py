from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from app.database import get_db
from app.models.conversation import Conversation, Message
from sqlalchemy.orm import Session

router = APIRouter()
templates = Jinja2Templates(directory='app/templates')

@router.get('/')
def admin_index(request: Request, db: Session = Depends(get_db)):
    conversations = db.query(Conversation).order_by(Conversation.created_at.desc()).limit(50).all()
    return templates.TemplateResponse('admin.html', {'request': request, 'conversations': conversations})
