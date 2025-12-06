from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from datetime import datetime
from app.utils.chatgpt_api import get_chat_response, stream_chat_response
from app.schemas.message_schema import MessageResponse, MessageRequest
from app.database import get_db
from app.models.conversation import Conversation, Message as MessageModel
from sqlalchemy.orm import Session
import uuid
import json

router = APIRouter()

message_buffer = {}  # 간단한 메모리 버퍼: {user_id: [messages...]}

def add_to_buffer(user_id: str, msg: dict):
    message_buffer.setdefault(user_id, []).append(msg)

@router.websocket("/ws/chat")
async def websocket_endpoint(websocket: WebSocket, db: Session = Depends(get_db)):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)
            user_id = payload.get("user_id", str(uuid.uuid4()))
            conversation_id = payload.get("conversation_id")
            message = payload.get("message", "")

            # 간단한 필터 예시
            if any(x in message for x in ['금지어1','금지어2']):
                await websocket.send_json({"role":"assistant","content":"금지된 내용이 포함되어 있어 처리할 수 없습니다.","conversation_id":conversation_id, "timestamp": datetime.utcnow().isoformat()})
                continue

            # build context (메모리 버퍼 + 최근 DB 메시지 간단 결합)
            context = [{"role":"system","content":"친절한 한국어 상담 챗봇입니다."}]
            for m in message_buffer.get(user_id, []):
                context.append({"role": m.get("role"), "content": m.get("content")})
            context.append({"role":"user","content": message})

            # ChatGPT 호출 (비동기)
            try:
                response_text = await get_chat_response(context)
            except Exception as e:
                await websocket.send_json({"role":"assistant","content":"응답 생성 중 오류가 발생했습니다.","conversation_id":conversation_id, "timestamp": datetime.utcnow().isoformat()})
                continue

            # DB 저장 (간단한 동기 작업)
            conv_id = conversation_id or str(uuid.uuid4())
            # conversation 생성/조회
            conv = db.query(Conversation).filter_by(id=conv_id).first()
            if not conv:
                conv = Conversation(id=conv_id, user_id=user_id, created_at=datetime.utcnow())
                db.add(conv); db.commit(); db.refresh(conv)
            msg = MessageModel(conversation_id=conv.id, role="assistant", content=response_text, timestamp=datetime.utcnow())
            db.add(msg); db.commit(); db.refresh(msg)

            # 메모리 버퍼 저장
            add_to_buffer(user_id, {"role":"assistant","content":response_text})

            # 응답 전송
            resp = MessageResponse(conversation_id=conv.id, role="assistant", content=response_text, timestamp=datetime.utcnow())
            await websocket.send_json(resp.dict())
    except WebSocketDisconnect:
        # 클라이언트 연결 해제 처리
        return
    except Exception as e:
        try:
            await websocket.close()
        except:
            pass
        return
