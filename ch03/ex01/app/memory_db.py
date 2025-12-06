
import asyncio
from typing import Dict, List, Optional
from datetime import datetime

_db: Dict[int, Dict] = {}
_id_seq = 0
_lock = asyncio.Lock()

async def _next_id() -> int:
    global _id_seq
    _id_seq += 1
    return _id_seq

async def create_record(data: Dict) -> Dict:
    async with _lock:
        new_id = await _next_id()
        record = {"id": new_id, "created_at": datetime.utcnow().isoformat(), **data}
        _db[new_id] = record
        return record

async def read_record(record_id: int) -> Optional[Dict]:
    async with _lock:
        return _db.get(record_id)

async def list_records() -> List[Dict]:
    async with _lock:
        return list(_db.values())

async def update_record(record_id: int, data: Dict) -> Optional[Dict]:
    async with _lock:
        if record_id not in _db:
            return None
        record = {"id": record_id, "created_at": _db[record_id]["created_at"], **data, "updated_at": datetime.utcnow().isoformat()}
        _db[record_id] = record
        return record

async def patch_record(record_id: int, partial: Dict) -> Optional[Dict]:
    async with _lock:
        if record_id not in _db:
            return None
        rec = _db[record_id].copy()
        rec.update(partial)
        rec["updated_at"] = datetime.utcnow().isoformat()
        _db[record_id] = rec
        return rec

async def delete_record(record_id: int) -> bool:
    async with _lock:
        if record_id in _db:
            del _db[record_id]
            return True
        return False
