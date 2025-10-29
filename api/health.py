# app/api/misc.py
import psutil
from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/stats")
async def stats():
    return {
        "cpu_percent": psutil.cpu_percent(),
        "memory_percent": psutil.virtual_memory().percent,
        "tasks_running": len(psutil.pids()),
    }


@router.get("/live")
async def ping():
    return {"status": "alive"}
