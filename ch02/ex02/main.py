# ch02_ex02_response.py
from fastapi import FastAPI, status, HTTPException
from fastapi.responses import JSONResponse, ORJSONResponse, Response, FileResponse, StreamingResponse
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

# 1. JSON 기본 응답 및 Response 클래스 사용
class Item(BaseModel):
    id: int
    name: str

@app.get("/default")
def default_return():
    return {"msg": "hello", "items": [1, 2, 3]}

@app.get("/custom_json", response_class=JSONResponse)
def custom_json():
    return JSONResponse(content={"status": "ok"}, headers={"X-Custom": "value"})

@app.get("/fastjson", response_class=ORJSONResponse)
def fast_json():
    return ORJSONResponse({"status": "fast"})

@app.get("/download-file")
def download_file():
    return FileResponse("/path/to/image.png", filename="image.png")

@app.get("/stream")
def stream_numbers():
    def number_generator():
        for i in range(5):
            yield f"chunk {i}\n"
    return StreamingResponse(number_generator(), media_type="text/plain")


# 2. 상태 코드 설정
@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item():
    return {"result": "created"}

@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.get("/maybe")
def maybe_fail(flag: bool):
    if not flag:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="flag required")
    return {"ok": True}


# 3. 응답 모델 및 데이터 검증
class UserInDB(BaseModel):
    id: int
    username: str
    hashed_password: str

class UserOut(BaseModel):
    id: int
    username: str

@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    user = UserInDB(id=user_id, username="alice", hashed_password="secret")
    return user


# 4. ORM 객체 응답 및 옵션 설정
class UserOutORM(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True

def get_user_from_db(user_id: int):
    class DummyUser:
        def __init__(self, id, username):
            self.id = id
            self.username = username
    return DummyUser(user_id, "bob")

@app.get("/orm-user/{user_id}", response_model=UserOutORM)
def orm_user(user_id: int):
    user_obj = get_user_from_db(user_id)
    return user_obj


# 5. 문서화 및 alias 처리
class ItemOut(BaseModel):
    id: int = Field(..., example=1)
    displayName: str = Field(..., alias="display_name")

@app.get("/items/{id}", response_model=ItemOut)
def read_item(id: int):
    return {"id": id, "display_name": "My Item"}
