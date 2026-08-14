import os
from pydantic import BaseModel


class Settings(BaseModel):
    camera_source: str = os.getenv("CAMERA_SOURCE", "0")  # webcam index or RTSP URL
    model_path: str = os.getenv("MODEL_PATH", "models/haarcascade_car.xml")
    min_size: int = int(os.getenv("MIN_SIZE", "35"))  # minimum detection size in pixels
    sample_interval: float = float(os.getenv("SAMPLE_INTERVAL", "0.1"))  # seconds between frames
    keep_jpeg: bool = bool(int(os.getenv("KEEP_JPEG", "1")))  # store last JPEG for snapshot endpoint
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))


settings = Settings()

