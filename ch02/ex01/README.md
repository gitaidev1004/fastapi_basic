# ch02_ex01 - FastAPI 예제 모음

이 압축파일은 FastAPI 2.1절(요청 처리) 실습용 예제 프로젝트입니다.
다음 파일이 포함되어 있습니다:

- `main.py` : 다양한 엔드포인트 예제 (sync/async, path/query, Pydantic, CRUD, file upload/download)
- `requirements.txt` : 필요한 패키지 목록
- `run_examples.sh` : 실행 및 curl 명령 예제

## 실행 방법 (로컬)
1. 가상환경 생성(권장)
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

2. 의존성 설치
```bash
pip install -r requirements.txt
```

3. 서버 실행
```bash
uvicorn main:app --reload --port 8000
```

4. 엔드포인트 예시
- Root: `GET http://127.0.0.1:8000/`
- Sync/Async: `GET /sync`, `GET /async`
- Path + Query: `GET /items/1?q=test&limit=5`
- Create user: `POST /users` (JSON body with username, email, optional addresses)
- CRUD for items: `POST /items`, `PUT/PATCH/DELETE /items/{item_id}`
- File upload: `POST /uploadfile` (form file)
- File download: `GET /download/{filename}`

## curl 예제
```bash
# GET root
curl -v http://127.0.0.1:8000/

# POST user
curl -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" \
  -d '{ "username": "kim", "email": "kim@example.com" }'

# Create item
curl -X POST http://127.0.0.1:8000/items -H "Content-Type: application/json" \
  -d '{ "name": "apple", "price": 1.23 }'

# Upload file
curl -F "file=@/path/to/local/file.txt" http://127.0.0.1:8000/uploadfile
```
