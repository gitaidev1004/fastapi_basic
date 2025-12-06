# storage_policy.py
from datetime import datetime
from pathlib import Path
from uuid import uuid4
from sqlalchemy import Table, Column, Integer, String, DateTime, MetaData

UPLOAD_ROOT = Path("uploads")

def make_storage_path(original_filename: str) -> Path:
    now = datetime.utcnow()
    subdir = UPLOAD_ROOT / f"{now.year}" / f"{now.month:02d}" / f"{now.day:02d}"
    subdir.mkdir(parents=True, exist_ok=True)
    ext = Path(original_filename).suffix
    unique_name = f"{uuid4().hex}{ext}"
    return subdir / unique_name

# Example SQLAlchemy Core table for metadata (illustrative)
metadata = MetaData()
uploaded_files = Table(
    "uploaded_files", metadata,
    Column("id", Integer, primary_key=True),
    Column("original_name", String, nullable=False),
    Column("stored_path", String, nullable=False),
    Column("content_type", String),
    Column("size", Integer),
    Column("uploaded_by", String),
    Column("created_at", DateTime),
)
