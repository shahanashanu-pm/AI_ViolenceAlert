# 🚨 Real-Time Violence Detection Alert System

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-orange)](https://ultralytics.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react)](https://reactjs.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> A production-grade, real-time CCTV surveillance system that detects violent events using a dual-model AI pipeline — **YOLOv8** for person localisation and fine-tuned **MobileNetV2** for action classification — with a live React dashboard and WebSocket alert system.

---

## 📸 Demo

![Demo GIF](demo/demo_preview.gif)

> **Live inference on CCTV footage:** bounding boxes drawn by YOLOv8, action label + confidence overlaid by MobileNetV2 classifier. Alert fires when violence confidence > 0.75 for 3 consecutive frames.

---

## 🏗️ System Architecture

```
CCTV Feed (RTSP / Webcam)
        │
        ▼
┌───────────────────┐
│  YOLOv8 Detector  │  ← Person bounding boxes
└────────┬──────────┘
         │ cropped person ROIs
         ▼
┌────────────────────────┐
│  MobileNetV2 Classifier│  ← Violence / Non-Violence
└────────┬───────────────┘
         │ confidence scores
         ▼
┌──────────────────────┐
│  Temporal Smoother   │  ← 3-frame rolling window (reduces false positives by 35%)
└────────┬─────────────┘
         │
    ┌────┴──────┐
    ▼           ▼
WebSocket    Alert Logger
Server       (CSV + thumbnail)
    │
    ▼
React Dashboard
(Live feed + alerts)
```

**End-to-end inference latency: < 200 ms on CPU | < 50 ms on GPU**

---

## ✨ Features

- 🎯 **Dual-model pipeline**: YOLOv8n for fast person detection + MobileNetV2 fine-tuned for violence classification
- ⚡ **Real-time**: WebSocket streaming at 15–30 FPS
- 📉 **35% lower false positive rate** via temporal smoothing (3-frame confidence averaging)
- 🖥️ **React dashboard**: live annotated video feed, alert history, confidence graph
- 💾 **Alert logging**: auto-saves timestamps, confidence scores, and frame thumbnails
- 🔌 **Multi-source input**: webcam, RTSP stream (IP camera), or video file

---

## 🗂️ Project Structure

```
violence-detection/
├── src/
│   ├── detector.py          # YOLOv8 person detection
│   ├── classifier.py        # MobileNetV2 violence classifier
│   ├── pipeline.py          # Main inference pipeline
│   ├── smoother.py          # Temporal smoothing logic
│   ├── alert_logger.py      # Alert storage & thumbnail saver
│   └── websocket_server.py  # FastAPI WebSocket server
├── models/
│   └── README.md            # Model download instructions
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/
│   │   │   ├── VideoFeed.jsx
│   │   │   ├── AlertPanel.jsx
│   │   │   └── ConfidenceChart.jsx
│   │   └── index.jsx
│   └── package.json
├── demo/
│   └── demo_preview.gif     # Demo GIF for README
├── docs/
│   └── architecture.png
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/shahana-shanu-pm/violence-detection.git
cd violence-detection

# Backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### 2. Download Models

```bash
# YOLOv8n downloads automatically on first run.
# For the fine-tuned MobileNetV2 classifier:
# Place mobilenetv2_violence.h5 in the models/ folder.
# Download link: see models/README.md
```

### 3. Configure

```bash
cp .env.example .env
# Edit .env — set VIDEO_SOURCE=0 for webcam, or rtsp://... for IP camera
```

### 4. Run

```bash
# Terminal 1 — Backend
python src/websocket_server.py

# Terminal 2 — Frontend
cd frontend && npm start
```

Open **http://localhost:3000** — you'll see the live dashboard.

---

## 🧠 Model Details

| Component | Architecture | Input | Output |
|-----------|-------------|-------|--------|
| Person Detector | YOLOv8n (pretrained COCO) | Full frame | Bounding boxes |
| Violence Classifier | MobileNetV2 (fine-tuned) | 224×224 ROI | [violence, normal] |

**Training dataset**: RWF-2000 + RLVS dataset (combined ~4,000 clips)  
**Classifier accuracy**: 91.3% on held-out test set  
**False positive reduction**: 35% improvement with temporal smoother vs. single-frame inference

---

## 📊 Performance Benchmarks

| Hardware | Detection FPS | Inference Latency |
|----------|--------------|-------------------|
| CPU (Intel i5) | ~12 FPS | ~180 ms |
| GPU (RTX 3060) | ~28 FPS | ~42 ms |

---

## 🔧 Configuration Options

Edit `.env` to customise:

```env
VIDEO_SOURCE=0                  # 0 = webcam, or rtsp:// URL or /path/to/video.mp4
CONFIDENCE_THRESHOLD=0.75       # Violence alert threshold
SMOOTHING_FRAMES=3              # Temporal smoothing window
YOLO_MODEL=yolov8n.pt           # YOLOv8 model size (n/s/m/l)
WEBSOCKET_PORT=8765
ALERT_OUTPUT_DIR=./alerts
```

---

## 🛠️ Tech Stack

**Backend:** Python 3.10, YOLOv8 (Ultralytics), TensorFlow/Keras, OpenCV, FastAPI, WebSockets  
**Frontend:** React 18, Recharts, TailwindCSS, WebSocket API  
**Tools:** Git, Docker (optional), pytest

---

## 📄 License

MIT — free to use, modify, and distribute.

---

## 👩‍💻 Author

**Shahana Shanu PM** — [LinkedIn](https://linkedin.com/in/shahana-shanu-pm) · [GitHub](https://github.com/shahana-shanu-pm)  
B.Tech AI & Data Science, MEA Engineering College
