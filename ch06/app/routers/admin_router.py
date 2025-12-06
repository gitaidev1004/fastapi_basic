from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from app.services.recommendation import RecommendationService
from app.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = "demo-secret-key"
ALGORITHM = "HS256"

service = RecommendationService()

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        role = payload.get("role")
        if user_id is None or role is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"user_id": user_id, "role": role}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

def admin_required(current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return current_user

@router.get("/admin/dashboard")
async def admin_dashboard(current_user: dict = Depends(admin_required)):
    return {"message": "admin dashboard"}

@router.post("/admin/model/upload")
async def upload_model(file: UploadFile = File(...), current_user: dict = Depends(admin_required)):
    contents = await file.read()
    fn = f"app/models_uploaded/{file.filename}"
    with open(fn, "wb") as f:
        f.write(contents)
    # optionally instruct service to load
    try:
        service.load_model(fn)
    except Exception:
        pass
    return {"filename": file.filename, "status": "uploaded"}
