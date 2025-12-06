# upload_example.py
from fastapi import FastAPI, UploadFile, File, HTTPException, status, Depends
from typing import List
import aiofiles
from uuid import uuid4
from pathlib import Path

app = FastAPI(title="File Upload Example")
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
ALLOWED_EXT = {".png", ".jpg", ".jpeg", ".pdf"}
ALLOWED_MIME_PREFIX = {"image/", "application/pdf"}

async def save_upload_file(upload_file: UploadFile, destination: Path) -> None:
    async with aiofiles.open(destination, "wb") as out_file:
        while True:
            chunk = await upload_file.read(1024 * 64)  # 64KB
            if not chunk:
                break
            await out_file.write(chunk)
    await upload_file.close()

def secure_filename(original: str) -> str:
    ext = Path(original).suffix
    return f"{uuid4().hex}{ext}"

def validate_file_type(filename: str, content_type: str):
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXT:
        raise HTTPException(status_code=400, detail="Invalid file extension")
    if not any(content_type.startswith(pref) for pref in ALLOWED_MIME_PREFIX):
        raise HTTPException(status_code=400, detail="Invalid content type")

@app.post("/upload-file")
async def upload_file(file: UploadFile = File(...)):
    validate_file_type(file.filename, file.content_type or "")
    filename = secure_filename(file.filename)
    dest = UPLOAD_DIR / filename

    total = 0
    async with aiofiles.open(dest, "wb") as out_file:
        while True:
            chunk = await file.read(1024 * 64)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_FILE_SIZE:
                await file.close()
                await out_file.close()
                dest.unlink(missing_ok=True)
                raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                                    detail="File too large")
            await out_file.write(chunk)
    await file.close()
    return {"filename": filename, "size": total, "content_type": file.content_type}

@app.post("/upload-multiple")
async def upload_multiple(files: List[UploadFile] = File(...)):
    saved = []
    for f in files:
        validate_file_type(f.filename, f.content_type or "")
        safe_name = secure_filename(f.filename)
        dest = UPLOAD_DIR / safe_name
        await save_upload_file(f, dest)
        saved.append({"original": f.filename, "saved_as": safe_name})
    return {"files": saved}
