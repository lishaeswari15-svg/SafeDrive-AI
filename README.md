

# SafeDrive AI
### Intelligent Driver Monitoring and Alert System

## 1. Project Overview

SafeDrive AI is a real-time Intelligent Driver Monitoring and Alert System prototype developed using Python, OpenCV and MediaPipe.

The system monitors the driver's facial movements through a webcam and identifies possible signs of drowsiness, distraction and yawning.

When an abnormal condition is detected, the system displays a visual warning. Detection events are automatically recorded with date and time in a CSV file.

## 2. Problem Statement

Driver drowsiness and distraction are important factors that can contribute to road accidents.

Traditional driving systems may not continuously monitor the driver's facial behaviour. A low-cost monitoring prototype can help identify possible signs of driver fatigue and distraction.

## 3. Proposed Solution

SafeDrive AI uses real-time webcam input and facial landmark detection to monitor the driver's condition.

The system analyses:
- Eye closure for drowsiness detection.
- Head movement for distraction detection.
- Mouth opening for yawning detection.

It provides visual alerts and records detected events for later analysis.

## 4. Key Features

- Real-time webcam monitoring
- Face detection and facial landmark tracking
- Eye closure-based drowsiness detection
- Head movement-based distraction detection
- Mouth opening-based yawning detection
- Visual warning alerts
- Automatic event logging
- Date and time recording in CSV format

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Facial landmark detection |
| NumPy | Numerical calculations |
| CSV | Detection event storage |

## 6. System Requirements

### Hardware
- Laptop or desktop computer
- Working webcam
- 4 GB RAM recommended

### Software
- Python 3.11
- Visual Studio Code
- OpenCV
- MediaPipe
- NumPy

## 7. Working Principle

### Step 1 – Webcam Input
The webcam continuously captures the driver's face.

### Step 2 – Face Landmark Detection
MediaPipe identifies facial landmarks, including eye and mouth regions.

### Step 3 – Drowsiness Detection
The system analyses eye closure to identify possible drowsiness.

### Step 4 – Distraction Detection
Head movement is analysed to identify possible driver distraction.

### Step 5 – Yawning Detection
Mouth opening is analysed to identify possible yawning.

### Step 6 – Alert Generation
Visual warning messages are displayed when a monitored condition is detected.

### Step 7 – Event Logging
Detected events are stored automatically in `safedrive_events.csv` with date and time.

## 8. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/lishaeswari15-svg/SafeDrive-AI.git
```

### Step 2: Open the Project Folder

```bash
cd SafeDrive-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python main.py
```

Allow webcam access when requested.

Press **Q** to close the camera window.

## 9. Event Logging

The application automatically stores detected events in:

`safedrive_events.csv`

The CSV file maintains a record of detected conditions along with their date and time.

## 10. Testing and Results

| Test Condition | Expected Behaviour |
|---|---|
| Normal attentive condition | Attentive status |
| Eye closure | Drowsiness alert |
| Head movement | Distraction alert |
| Yawning | Yawning alert |

The prototype successfully demonstrated visual alerts for the tested drowsiness, distraction and yawning conditions.

## 11. Future Enhancements

- Improved detection accuracy under different lighting conditions
- Advanced driver monitoring dashboard
- Integration with embedded hardware
- FPGA-based implementation
- Optimised AI-based detection
- Additional driver safety monitoring features

## 12. Project Repository

GitHub Repository:

https://github.com/lishaeswari15-svg/SafeDrive-AI

## 13. Disclaimer

SafeDrive AI is an educational and experimental prototype. It is not a certified vehicle safety system and must not be relied upon as a substitute for driver attention or professional automotive safety equipment.

## 14. Project Screenshots

### Normal Attentive Condition

![Attentive](screenshot/Screenshot%202026-12-20%20011136.png)

### Drowsiness Detection Alert

![Drowsiness Alert](screenshot/Screenshot%202026-12-20%20011201.png)

### Yawning Detection Alert

![Yawning Alert](screenshot/Screenshot%202026-12-20%20011219.png)
