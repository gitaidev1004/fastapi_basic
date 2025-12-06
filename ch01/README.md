# 🚀 FastAPI First App

## 1️⃣ 설치
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

## 2️⃣ 실행
```bash
uvicorn app.main:app --reload
```
브라우저에서 확인:
- http://127.0.0.1:8000/
- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## 3️⃣ 테스트 실행
```bash
pytest -v
```

## 4️⃣ 주요 엔드포인트
| Method | Endpoint | 설명 |
|---------|-----------|------|
| GET | `/` | 기본 인사 메시지 |
| GET | `/items/{item_id}` | 경로 매개변수 예제 |
| POST | `/items/` | JSON Body 검증 |
| GET | `/async` | 비동기 응답 테스트 |
