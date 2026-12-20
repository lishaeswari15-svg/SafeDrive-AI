# SafeDrive AI
### Intelligent Driver Monitoring and Alert System

## Project Overview
SafeDrive AI is a real-time driver monitoring prototype designed to improve road safety by detecting driver drowsiness, distraction and yawning using a webcam.

## Features
- Real-time face detection
- Eye closure-based drowsiness detection
- Head movement-based distraction detection
- Yawning detection
- Visual warning alerts
- Automatic event logging with date and time in CSV

## Technologies Used
- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- CSV

## Requirements
- Laptop or computer
- Webcam
- Python 3.11
- VS Code

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```powershell
.\venv\Scripts\python.exe main.py
```

4. Allow webcam access.
5. Press Q to close the camera window.

## Event Logging
Detection events are automatically saved in:

`safedrive_events.csv`

## Project Objective
To develop a low-cost driver monitoring prototype that identifies possible signs of drowsiness and distraction and provides visual alerts.

## Future Improvements
- Improved detection accuracy
- Advanced driver monitoring dashboard
- Hardware integration
- Embedded AI implementation

## Disclaimer
This is an educational prototype and is not a certified vehicle safety system. It should not be relied upon while driving.