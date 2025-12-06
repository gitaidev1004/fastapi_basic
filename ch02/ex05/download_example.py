# download_example.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import mimetypes

app = FastAPI(title="File Download Example")
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Static files mount (be careful with auth in production)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/download/{filename}")
def download_file(filename: str):
    file_path = (UPLOAD_DIR / filename).resolve()
    if not str(file_path).startswith(str(UPLOAD_DIR.resolve())) or not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(path=file_path, filename=filename, media_type=mimetypes.guess_type(str(file_path))[0] or "application/octet-stream")

@app.get("/stream/{filename}")
def stream_file(filename: str):
    file_path = (UPLOAD_DIR / filename).resolve()
    if not str(file_path).startswith(str(UPLOAD_DIR.resolve())) or not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    def iterfile():
        with open(file_path, mode="rb") as f:
            for chunk in iter(lambda: f.read(1024 * 64), b""):
                yield chunk

    return StreamingResponse(iterfile(), media_type="application/octet-stream")
