"""Real-time driver drowsiness detection.

python main.py                    # webcam 0, terminal bell
python main.py --gpio 18          # Raspberry Pi buzzer on GPIO18
python main.py --source video.mp4 --no-window"""
import argparse
import csv
import time

import cv2
import mediapipe as mp
import numpy as np

from drowsiness.alarm import Alarm
from drowsiness.metrics import LEFT_EYE, MOUTH, RIGHT_EYE, eye_aspect_ratio, mouth_aspect_ratio
from drowsiness.monitor import DrowsinessMonitor

ap = argparse.ArgumentParser()
ap.add_argument("--source", default="0")
ap.add_argument("--gpio", type=int, help="buzzer GPIO pin (Raspberry Pi)")
ap.add_argument("--ear", type=float, default=0.21)
ap.add_argument("--seconds", type=float, default=1.5)
ap.add_argument("--no-window", action="store_true")
args = ap.parse_args()

monitor = DrowsinessMonitor(ear_threshold=args.ear, closed_seconds=args.seconds)
alarm = Alarm(args.gpio)
mesh = mp.solutions.face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True)
cap = cv2.VideoCapture(int(args.source) if args.source.isdigit() else args.source)
log = csv.writer(open("events.csv", "a", newline=""))
last_event, fps_t, frames = None, time.time(), 0

while True:
    ok, frame = cap.read()
    if not ok:
        break
    h, w = frame.shape[:2]
    res = mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    event, text = None, "no face"
    if res.multi_face_landmarks:
        lm = np.array([(p.x * w, p.y * h) for p in res.multi_face_landmarks[0].landmark])
        ear = (eye_aspect_ratio(lm[LEFT_EYE]) + eye_aspect_ratio(lm[RIGHT_EYE])) / 2
        mar = mouth_aspect_ratio(lm[MOUTH])
        event = monitor.update(time.time(), ear, mar)
        text = f"EAR {ear:.2f}  MAR {mar:.2f}  yawns {monitor.yawns}"
        for i in LEFT_EYE + RIGHT_EYE:
            cv2.circle(frame, tuple(lm[i].astype(int)), 2, (0, 255, 0), -1)
    alarm.set(event is not None)
    if event and event != last_event:
        log.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), event])
        print("ALERT:", event)
    last_event = event

    frames += 1
    fps = frames / (time.time() - fps_t)
    if event:
        cv2.rectangle(frame, (0, 0), (w, h), (0, 0, 255), 12)
        cv2.putText(frame, f"ALERT: {event}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
    cv2.putText(frame, f"{text}  {fps:.0f} fps", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
    if not args.no_window:
        cv2.imshow("drowsiness", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
alarm.set(False)
