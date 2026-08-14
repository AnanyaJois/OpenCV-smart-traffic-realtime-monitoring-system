Place your Haar cascade file here, e.g. `haarcascade_car.xml`.
If you don't have one, start with OpenCV samples or a vehicle-specific cascade.

Smart Traffic Monitoring System
This project uses computer vision (OpenCV) to detect and count vehicles using a webcam feed. It includes a FastAPI backend and a simple frontend UI to display live traffic counts.

Features

- Real-time object detection using Haarcascade
- Live count display
- FastAPI backend with REST endpoints
- Web interface for monitoring

How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run the server:
   python -m server.main

3. Open browser:
   http://127.0.0.1:3000 or http://127.0.0.1.8000

Note:
Detection accuracy may vary due to limitations of Haarcascade model.