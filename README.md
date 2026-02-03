# 🪖 Helmet & Licence Plate Detection with Automated Email Alert

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![YOLO](https://img.shields.io/badge/YOLO-Object%20Detection-red)
![Status](https://img.shields.io/badge/Project-Academic-success)

---

## 📄 Resume / Placement-Ready Summary

**Helmet & Licence Plate Detection System** is an AI-based traffic surveillance project that automatically detects **helmet violations by two-wheeler riders**, extracts **vehicle licence plate numbers**, and sends **real-time email alerts** with visual evidence. The system leverages **YOLO deep learning models**, **OpenCV**, and **OCR** to improve road safety enforcement and reduce manual monitoring.

**Key Skills Demonstrated:**

* Computer Vision & Deep Learning
* Object Detection (YOLO)
* OCR & Image Processing
* Python Automation
* Real-time Violation Alerting (SMTP)

---

## 🧠 IEEE-Style Project Description

### Abstract

Road traffic accidents caused by helmet violations remain a major safety concern. This project presents an automated system for detecting helmet violations in two-wheeler riders using deep learning-based object detection. The proposed approach employs the YOLO algorithm to identify helmet usage and vehicle licence plates from image or video streams. Upon detection of a violation, Optical Character Recognition (OCR) is applied to extract the licence plate number, and an automated email alert containing visual evidence is generated. Experimental results demonstrate accurate detection and efficient real-time performance, making the system suitable for intelligent traffic monitoring applications.

### Keywords

Helmet Detection, Licence Plate Recognition, YOLO, OpenCV, OCR, Traffic Surveillance

---

## 🚦 Problem Statement

Manual monitoring of helmet violations is inefficient and prone to human error. An automated solution is required to ensure consistent enforcement, enhance road safety, and support smart traffic systems.

---

## 🛠️ Tech Stack

* **Language:** Python
* **Deep Learning:** YOLO
* **Computer Vision:** OpenCV
* **OCR:** Tesseract OCR
* **Email Automation:** SMTP
* **Libraries:** NumPy, imutils

---

## ⚙️ System Workflow

1. Input image or video capture
2. Two-wheeler and rider detection
3. Helmet presence classification using YOLO
4. Violation detection (no helmet)
5. Licence plate detection and OCR extraction
6. Email alert with image, plate number, and timestamp

---

## 📂 Project Structure

```
Helmet Licence Plate Detection and Mail/
│
├── models/                # YOLO weights and configuration files
├── images/                # Input images / video frames
├── output/                # Detection results and evidence images
├── mail/                  # Email configuration module
├── detect_helmet.py       # Helmet detection logic
├── plate_detection.py     # Licence plate detection & OCR
├── send_mail.py           # Email automation
├── requirements.txt       # Project dependencies
└── README.md
```

---

## 📸 Exact Screenshots to Add (VERY IMPORTANT for Placements)

Add these screenshots in the README or repository:

1. **Input Image** – Raw traffic image with two-wheeler
2. **Helmet Detection Output** – Bounding box showing helmet / no-helmet
3. **Licence Plate Detection** – Cropped plate image
4. **OCR Result** – Extracted licence plate number
5. **Email Alert Screenshot** – Mail received with attachment

👉 Place screenshots inside a folder named `screenshots/`

---

## ▶️ How to Run

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Configure Email

Update sender email and app password inside `send_mail.py`.

### 3️⃣ Run Detection

```bash
python detect_helmet.py
```

---

## 🧾 requirements.txt (Create this file)

```
opencv-python
numpy
imutils
pytesseract
Pillow
python-dotenv
```

---

## 🎯 Use Cases

* Smart traffic surveillance systems
* Automated traffic law enforcement
* Smart city infrastructure
* Road safety analytics

---

## 🚀 Future Enhancements

* Real-time CCTV video processing
* Cloud-based deployment
* Database storage of violations
* SMS and mobile app alerts
* Multi-vehicle tracking

---

## 👩‍💻 Author

**Kavitha P**

---

## 📜 License

Academic and educational use only.

---

⭐ *This project is highly suitable for Computer Vision, AI, and Smart City-based placements.*
