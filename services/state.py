from dataclasses import dataclass, field
from threading import Lock
from time import time
from typing import Dict, List, Optional, Tuple


@dataclass
class SystemState:
    lock: Lock = field(default_factory=Lock)
    last_frame_at: float = 0.0
    last_detection_at: float = 0.0
    last_error: Optional[str] = None
    running: bool = False
    objects: List[Dict] = field(default_factory=list)
    counts: Dict[str, int] = field(default_factory=dict)
    jpeg_bytes: Optional[bytes] = None
    fps: float = 0.0
    detection_fps: float = 0.0

    def snapshot(self) -> Dict:
        with self.lock:
            return {
                "last_frame_at": self.last_frame_at,
                "last_detection_at": self.last_detection_at,
                "last_error": self.last_error,
                "running": self.running,
                "counts": dict(self.counts),
                "objects": list(self.objects),
                "fps": self.fps,
                "detection_fps": self.detection_fps,
            }

    def update_frame(self, fps: float, jpeg: Optional[bytes]) -> None:
        with self.lock:
            self.last_frame_at = time()
            self.fps = fps
            if jpeg is not None:
                self.jpeg_bytes = jpeg

    def update_detections(
        self,
        detections: List[Dict],
        counts: Dict[str, int],
        detection_fps: float,
    ) -> None:
        with self.lock:
            self.last_detection_at = time()
            self.objects = detections
            self.counts = counts
            self.detection_fps = detection_fps

    def set_error(self, msg: str) -> None:
        with self.lock:
            self.last_error = msg

    def set_running(self, is_running: bool) -> None:
        with self.lock:
            self.running = is_running

