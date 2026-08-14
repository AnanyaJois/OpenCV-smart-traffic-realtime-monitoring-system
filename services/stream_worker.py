import threading
import time
from typing import Optional

import cv2

from server.config import settings
from server.detection import DetectionEngine
from server.services.state import SystemState
from server.utils import encode_jpeg, summarize_counts


class StreamWorker:
    def __init__(self, state: SystemState, engine: DetectionEngine) -> None:
        self.state = state
        self.engine = engine
        self._thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._run_loop, daemon=True)
        self._thread.start()
        self.state.set_running(True)

    def stop(self) -> None:
        self._stop_event.set()
        if self._thread:
            self._thread.join(timeout=2)
        self.state.set_running(False)

    def _run_loop(self) -> None:
        source = settings.camera_source
        cap = cv2.VideoCapture(int(source) if source.isdigit() else source)
        if not cap.isOpened():
            self.state.set_error(f"Failed to open camera source: {source}")
            self.state.set_running(False)
            return

        last_frame_time = time.time()
        while not self._stop_event.is_set():
            ok, frame = cap.read()
            now = time.time()
            if not ok:
                self.state.set_error("Camera frame read failed")
                time.sleep(0.5)
                continue

            fps = 1.0 / max(now - last_frame_time, 1e-3)
            last_frame_time = now

            jpeg = encode_jpeg(frame) if settings.keep_jpeg else None
            self.state.update_frame(fps=fps, jpeg=jpeg)

            detections = self.engine.detect(frame)
            counts = summarize_counts(detections)
            detection_fps = fps  # approximation; cheap Haar call
            serializable = [
                {"label": d.label, "confidence": d.confidence, "box": d.box}
                for d in detections
            ]
            self.state.update_detections(serializable, counts, detection_fps)

            time.sleep(settings.sample_interval)

        cap.release()

