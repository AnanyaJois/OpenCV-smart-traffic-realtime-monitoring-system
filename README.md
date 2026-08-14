# 🚦 Smart Traffic Monitoring System

A computer vision-based traffic monitoring system built with Python and OpenCV for vehicle detection and real-time traffic analysis. The system uses a FastAPI backend to process traffic data and provide monitoring information through API endpoints.

Screenshot:
<img width="1280" height="720" alt="image" src="https://github.com/user-attachments/assets/e6f06602-b760-4748-9b2e-a95d55916d2a" />


### Traffic Viewer Interface

![Traffic Viewer](screenshots/traffic-viewer.png)

> The screenshot shows the Traffic Viewer interface running locally. Real-time vehicle detection requires an active camera or video stream.

---

## ✨ Features

* Real-time vehicle detection using OpenCV
* Camera and video stream processing
* Vehicle counting and traffic analysis
* Haar Cascade-based object detection
* FastAPI backend for serving traffic data
* Health and status monitoring endpoints
* Configurable detection parameters
* Modular detection architecture for future AI/ML models
* Support for camera, video, and network stream sources

---

## 🛠️ Technology Stack

* **Python** – Core programming language
* **OpenCV** – Computer vision and image processing
* **FastAPI** – Backend API framework
* **Uvicorn** – ASGI server
* **NumPy** – Numerical and image-processing operations
* **Haar Cascade** – Vehicle detection model

---

## 📂 Project Structure

```text
OpenCV-smart-traffic-realtime-monitoring-system/
│
├── models/
│   └── haarcascade_car.xml
│
├── services/
│   └── detection_engine.py
│
├── screenshots/
│   └── traffic-viewer.png
│
├── main.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

* Python 3.10+
* pip
* Git
* Webcam, video file, or compatible camera stream

### 1. Clone the Repository

```bash
git clone https://github.com/AnanyaJois/OpenCV-smart-traffic-realtime-monitoring-system.git
cd OpenCV-smart-traffic-realtime-monitoring-system
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

For Windows:

```bash
.venv\Scripts\activate
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Detection Model

Place the required Haar Cascade model inside the `models` folder.

```text
models/haarcascade_car.xml
```

Update the model path in the project configuration if required.

### 5. Run the Application

```bash
uvicorn main:app --reload
```

The application will normally run at:

```text
http://127.0.0.1:8000
```

FastAPI documentation is available at:

```text
http://127.0.0.1:8000/docs
```

---

## 🧠 How It Works

```text
Camera / Video Stream
        ↓
Frame Capture
        ↓
OpenCV Processing
        ↓
Vehicle Detection
        ↓
Vehicle Counting
        ↓
Traffic Analysis
        ↓
FastAPI Backend
        ↓
Traffic Monitoring
```

The system captures frames from a camera or video source and processes them using OpenCV. The detection engine identifies vehicles using the configured Haar Cascade model and provides traffic information through the FastAPI backend.

---

## 🔌 API Endpoints

### Health Check

```http
GET /api/health
```

Returns the current system health and monitoring status.

### Detection Data

```http
GET /api/detections
```

Returns the latest vehicle detection and traffic information.

### Reload Detection Model

```http
POST /api/reload_model
```

Reloads the configured vehicle detection model.

### Update Configuration

```http
POST /api/config
```

Updates configurable detection parameters such as minimum detection size.

---

## 🎯 Use Cases

* Smart traffic monitoring
* Vehicle counting
* Traffic flow analysis
* Computer vision applications
* CCTV-based traffic analysis
* Smart-city traffic management

---

## 🔮 Future Enhancements

* Replace Haar Cascade with YOLO-based vehicle detection
* Classify vehicles into cars, bikes, buses, and trucks
* Add real-time traffic graphs
* Store historical traffic data in a database
* Add congestion detection
* Support RTSP/WebRTC streams
* Add authentication and admin access
* Deploy on Raspberry Pi or cloud infrastructure

---

## 📚 Learning Outcomes

This project provided practical experience with:

* Python
* OpenCV
* Computer vision
* Real-time video processing
* Object detection
* FastAPI
* REST APIs
* Modular software architecture

---

## 👩‍💻 Author
**Ananya Jois**
Computer Science & Engineering Student - GitHub: https://github.com/AnanyaJois
