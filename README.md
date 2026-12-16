# Driver Drowsiness Detection

Real-time fatigue alarm from a webcam: detects closed eyes and repeated yawning, and sounds a buzzer.

![Python](https://img.shields.io/badge/-Python-informational) ![OpenCV](https://img.shields.io/badge/-OpenCV-informational) ![MediaPipe](https://img.shields.io/badge/-MediaPipe-informational) ![Raspberry Pi](https://img.shields.io/badge/-Raspberry%20Pi-informational) ![Computer Vision](https://img.shields.io/badge/-Computer%20Vision-informational)

![Demo](docs/demo.gif)
<!-- TODO: record a 10–20 s demo and save it as docs/demo.gif -->

## Overview
MediaPipe Face Mesh gives 468 facial landmarks per frame. From them the system computes the **Eye Aspect Ratio** (EAR) and **Mouth Aspect Ratio** (MAR). A small state machine raises an alert when eyes stay closed longer than a set time (ignoring normal blinks) or when several yawns happen within a time window. Runs on a laptop or on a Raspberry Pi with a GPIO buzzer.

## Features
- EAR/MAR from Face Mesh landmarks — no dlib model download
- Blink-tolerant: alert only after eyes closed ≥ 1.5 s (configurable)
- Yawn counting within a sliding 5-minute window
- Terminal bell on PC, GPIO buzzer on Pi (`--gpio 18`)
- Event log (`events.csv`) and on-screen FPS
- Detection logic separated from camera code and covered by unit tests

## Architecture
```mermaid
flowchart LR
  C[Camera] --> M[MediaPipe Face Mesh]
  M --> E[EAR both eyes]
  M --> Y[MAR mouth]
  E & Y --> S[DrowsinessMonitor state machine]
  S -- eyes_closed / yawning --> A[Alarm: buzzer / bell]
  S --> L[events.csv]
```

## Hardware (optional, for in-car use)
- Raspberry Pi 4/5 + USB or Pi camera
- Active buzzer on GPIO18 (via transistor for loud buzzers)
- IR camera + IR LEDs for night driving

## Getting started
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python main.py                       # webcam + terminal bell
python main.py --gpio 18             # Raspberry Pi buzzer
python main.py --ear 0.23 --seconds 1.2
pytest                               # unit tests
```

## Project structure
```
main.py                    camera loop, drawing, logging
drowsiness/metrics.py      EAR / MAR maths
drowsiness/monitor.py      alert state machine (pure, testable)
drowsiness/alarm.py        bell or GPIO buzzer
tests/                     unit tests
```

## Design decisions
- **Time-based, not frame-based, thresholds** so behaviour is identical at 10 FPS on a Pi and 30 FPS on a laptop.
- **State machine isolated from OpenCV** so it can be unit-tested with synthetic (time, EAR, MAR) samples.
- EAR averaged over both eyes to reduce noise from head turns.
- MediaPipe instead of dlib: easier install, works on ARM, more stable landmarks.

## Testing
```bash
pytest
```
Covers EAR/MAR geometry, short blinks not alerting, sustained closure alerting, and yawn window expiry.

## Results
<!-- TODO: fill with your own measurements after running the project -->
| Metric | Value |
|---|---|
| EAR eyes open / closed (me) | _TODO_ |
| Detection delay for closed eyes | _TODO_ |
| False alarms in 10 min normal driving/sitting | _TODO_ |
| FPS laptop / Raspberry Pi | _TODO_ |

## Challenges & what I learned
<!-- TODO: write 3–4 bullets in your own words: what broke, how you debugged it, what you'd do differently.
     Interviewers ask about this section more than any other. -->
-
-
-

## Future work
- Head-pose (nodding) detection
- Per-driver EAR calibration at start-up
- Night mode with IR camera

## Related
Part of my [embedded & AI project collections](https://github.com/YOUR_GITHUB_USERNAME/raspberry-pi-iot-projects): [Arduino](https://github.com/YOUR_GITHUB_USERNAME/arduino-projects) · [Raspberry Pi & IoT](https://github.com/YOUR_GITHUB_USERNAME/raspberry-pi-iot-projects) · [AI & ML](https://github.com/YOUR_GITHUB_USERNAME/ai-ml-projects)

## License
MIT
