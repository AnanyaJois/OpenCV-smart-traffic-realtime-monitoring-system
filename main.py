from datetime import datetime
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from server.config import settings
from server.detection import DetectionEngine
from server.services.state import SystemState
from server.services.stream_worker import StreamWorker


app = FastAPI(title="Smart Traffic Monitoring System", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

state = SystemState()
engine = DetectionEngine(settings.model_path, 20)
worker = StreamWorker(state, engine)


class ReloadModelRequest(BaseModel):
    model_path: "models/haarcascade_car.xml"
    min_size: Optional[int] = None


class UpdateConfigRequest(BaseModel):
    min_size: Optional[int] = None
    sample_interval: Optional[float] = None


@app.on_event("startup")
def startup_event() -> None:
    worker.start()


@app.on_event("shutdown")
def shutdown_event() -> None:
    worker.stop()


@app.get("/api/health")
def health() -> dict:
    snap = state.snapshot()
    return {
        "status": "ok" if snap["running"] else "degraded",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "worker": snap,
    }


@app.get("/api/detections")
def detections() -> dict:
    return state.snapshot()


@app.get("/api/snapshot")
def snapshot():
    with state.lock:
        if state.jpeg_bytes is None:
            raise HTTPException(status_code=404, detail="No snapshot available yet")
        return {
            "jpeg_base64": state.jpeg_bytes.hex()
        }  # hex to keep it JSON-safe without b64 libs


@app.post("/api/reload_model")
def reload_model(body: ReloadModelRequest) -> dict:
    try:
        engine.reload(body.model_path, body.min_size or settings.min_size)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"status": "reloaded", "model_path": engine.cascade_path}


@app.post("/api/config")
def update_config(body: UpdateConfigRequest) -> dict:
    if body.min_size is not None:
        engine.reload(engine.cascade_path, body.min_size)
    if body.sample_interval is not None:
        from server import config

        config.settings.sample_interval = float(body.sample_interval)
    return {"status": "updated"}

from fastapi.responses import FileResponse
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB_DIR = os.path.join(BASE_DIR, "web")


@app.get("/")
def home_page():
    return FileResponse(os.path.join(WEB_DIR, "user.html"))


@app.get("/admin")
def admin_page():
    return FileResponse(os.path.join(WEB_DIR, "admin.html"))


@app.get("/user")
def user_page():
    return FileResponse(os.path.join(WEB_DIR, "user.html"))


@app.get("/style.css")
def css_file():
    return FileResponse(os.path.join(WEB_DIR, "style.css"))


