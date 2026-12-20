import cv2
import mediapipe as mp
import numpy as np
import time
import csv
import os
from datetime import datetime
from math import hypot

# =====================================
# SAFEDRIVE AI
# SOUND COMPLETELY REMOVED
# =====================================

EYE_THRESHOLD = 0.21
EYE_CLOSED_FRAMES = 15
DISTRACTION_FRAMES = 20
YAWN_FRAMES = 15

LOG_FILE = "safedrive_events.csv"

if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Time", "Event"])

# MediaPipe setup
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Camera setup
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Camera not detected.")
    face_mesh.close()
    exit()

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

eye_closed_count = 0
distraction_count = 0
yawn_count = 0

last_event = ""

def distance(p1, p2):
    return hypot(p1[0] - p2[0], p1[1] - p2[1])

def calculate_ear(points, indices):
    p = [points[i] for i in indices]

    vertical1 = distance(p[1], p[5])
    vertical2 = distance(p[2], p[4])
    horizontal = distance(p[0], p[3])

    if horizontal == 0:
        return 0

    return (vertical1 + vertical2) / (2 * horizontal)

def log_event(event):
    now = datetime.now()

    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            event
        ])

print("================================")
print("      SAFEDRIVE AI STARTED")
print("      SOUND: DISABLED")
print("================================")
print("Press Q to close camera")

try:
    while True:

        success, frame = cap.read()

        if not success:
            print("Camera frame unavailable")
            break

        frame = cv2.flip(frame, 1)
        height, width, _ = frame.shape

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)

        status = "ATTENTIVE"
        color = (0, 255, 0)

        if results.multi_face_landmarks:

            for face_landmarks in results.multi_face_landmarks:

                points = []

                for landmark in face_landmarks.landmark:
                    x = int(landmark.x * width)
                    y = int(landmark.y * height)
                    points.append((x, y))

                # Eye detection
                left_ear = calculate_ear(
                    points, [33, 160, 158, 133, 153, 144]
                )

                right_ear = calculate_ear(
                    points, [362, 385, 387, 263, 373, 380]
                )

                ear = (left_ear + right_ear) / 2

                # Mouth detection
                mouth_vertical = distance(points[13], points[14])
                mouth_horizontal = distance(points[78], points[308])

                mouth_ratio = (
                    mouth_vertical / mouth_horizontal
                    if mouth_horizontal != 0 else 0
                )

                # Approximate head direction
                left_side = points[33]
                right_side = points[263]
                nose = points[1]

                face_center = (left_side[0] + right_side[0]) / 2
                face_width = abs(right_side[0] - left_side[0])

                head_deviation = (
                    abs(nose[0] - face_center) / face_width
                    if face_width != 0 else 0
                )

                # Eye closure counter
                if ear < EYE_THRESHOLD:
                    eye_closed_count += 1
                else:
                    eye_closed_count = 0

                # Distraction counter
                if head_deviation > 0.18:
                    distraction_count += 1
                else:
                    distraction_count = 0

                # Yawning counter
                if mouth_ratio > 0.55:
                    yawn_count += 1
                else:
                    yawn_count = 0

                # Alert decisions (visual only)
                if eye_closed_count >= EYE_CLOSED_FRAMES:
                    status = "DROWSINESS ALERT"
                    color = (0, 0, 255)

                elif distraction_count >= DISTRACTION_FRAMES:
                    status = "DISTRACTION ALERT"
                    color = (0, 165, 255)

                elif yawn_count >= YAWN_FRAMES:
                    status = "YAWNING ALERT"
                    color = (255, 0, 255)

                # Draw face landmarks
                mp_drawing.draw_landmarks(
                    frame,
                    face_landmarks,
                    mp_face_mesh.FACEMESH_CONTOURS
                )

                cv2.putText(
                    frame,
                    f"EAR: {ear:.2f}",
                    (30, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Mouth: {mouth_ratio:.2f}",
                    (30, 135),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Head deviation: {head_deviation:.2f}",
                    (30, 170),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 0),
                    2
                )

        else:
            status = "NO FACE DETECTED"
            color = (0, 0, 255)

            eye_closed_count = 0
            distraction_count = 0
            yawn_count = 0

        # Log event when status changes
        if status != last_event:
            if status != "ATTENTIVE":
                log_event(status)

            last_event = status

        # Header
        cv2.rectangle(
            frame, (15, 15), (600, 65), (30, 30, 30), -1
        )

        cv2.putText(
            frame,
            "SAFEDRIVE AI - DRIVER MONITORING",
            (25, 48),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        # Status
        cv2.putText(
            frame,
            "STATUS: " + status,
            (30, height - 55),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            color,
            2
        )

        cv2.putText(
            frame,
            "SOUND: OFF | PRESS Q TO QUIT",
            (30, height - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.imshow(
            "SafeDrive AI - Driver Monitoring System",
            frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    cap.release()
    face_mesh.close()
    cv2.destroyAllWindows()

print("SafeDrive AI stopped.")
print("Event log:", LOG_FILE)
