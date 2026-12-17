<!-- ironman-theme -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2B0000,50:8B0000,100:C62828&height=120&section=header" width="100%" alt="" />

<img src="https://raw.githubusercontent.com/Sravan-tony/Sravan-tony/main/assets/arc-reactor.svg" width="80" alt="Arc reactor" />

<h1>Driver Drowsiness Detection</h1>

Real-time fatigue alarm from a webcam: detects closed eyes and repeated yawning, and sounds a buzzer.

![Python](https://img.shields.io/badge/-Python-B71C1C?style=flat-square) ![OpenCV](https://img.shields.io/badge/-OpenCV-B71C1C?style=flat-square) ![MediaPipe](https://img.shields.io/badge/-MediaPipe-B71C1C?style=flat-square) ![Raspberry Pi](https://img.shields.io/badge/-Raspberry%20Pi-B71C1C?style=flat-square) ![Computer Vision](https://img.shields.io/badge/-Computer%20Vision-B71C1C?style=flat-square)

</div>

<!-- TODO: record a 10–20 s demo, save it as docs/demo.gif, then add this line here:
![Demo](docs/demo.gif) -->

## Mission briefing · Overview
MediaPipe Face Mesh gives 468 facial landmarks per frame. From them the system computes the **Eye Aspect Ratio** (EAR) and **Mouth Aspect Ratio** (MAR). A small state machine raises an alert when eyes stay closed longer than a set time (ignoring normal blinks) or when several yawns happen within a time window. Runs on a laptop or on a Raspberry Pi with a GPIO buzzer.

## Capabilities · Features
- EAR/MAR from Face Mesh landmarks — no dlib model download
- Blink-tolerant: alert only after eyes closed ≥ 1.5 s (configurable)
- Yawn counting within a sliding 5-minute window
- Terminal bell on PC, GPIO buzzer on Pi (`--gpio 18`)
- Event log (`events.csv`) and on-screen FPS
- Detection logic separated from camera code and covered by unit tests

## Systems diagram · Architecture
```mermaid
flowchart TD
  C[Camera] --> M[MediaPipe Face Mesh]
  M --> E[EAR both eyes]
  M --> Y[MAR mouth]
  E & Y --> S[DrowsinessMonitor state machine]
  S -- eyes_closed / yawning --> A[Alarm: buzzer / bell]
  S --> L[events.csv]
```

## Components · Hardware (optional, for in-car use)
- Raspberry Pi 4/5 + USB or Pi camera
- Active buzzer on GPIO18 (via transistor for loud buzzers)
- IR camera + IR LEDs for night driving

## Boot sequence · Getting started
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Flight controls · Usage
```bash
python main.py                       # webcam + terminal bell
python main.py --gpio 18             # Raspberry Pi buzzer
python main.py --ear 0.23 --seconds 1.2
pytest                               # unit tests
```

## Blueprint · Project structure
```
main.py                    camera loop, drawing, logging
drowsiness/metrics.py      EAR / MAR maths
drowsiness/monitor.py      alert state machine (pure, testable)
drowsiness/alarm.py        bell or GPIO buzzer
tests/                     unit tests
```

## Engineering notes · Design decisions
- **Time-based, not frame-based, thresholds** so behaviour is identical at 10 FPS on a Pi and 30 FPS on a laptop.
- **State machine isolated from OpenCV** so it can be unit-tested with synthetic (time, EAR, MAR) samples.
- EAR averaged over both eyes to reduce noise from head turns.
- MediaPipe instead of dlib: easier install, works on ARM, more stable landmarks.

## Diagnostics · Testing
```bash
pytest
```
Covers EAR/MAR geometry, short blinks not alerting, sustained closure alerting, and yawn window expiry.

## Flight data · Results
<!-- TODO: fill with your own measurements after running the project -->
| Metric | Value |
|---|---|
| EAR eyes open / closed (me) | _TODO_ |
| Detection delay for closed eyes | _TODO_ |
| False alarms in 10 min normal driving/sitting | _TODO_ |
| FPS laptop / Raspberry Pi | _TODO_ |

## Debrief · Challenges & what I learned
<!-- TODO: write 3–4 bullets in your own words: what broke, how you debugged it, what you'd do differently.
     Interviewers ask about this section more than any other. -->
-
-
-

## Next upgrades · Future work
- Head-pose (nodding) detection
- Per-driver EAR calibration at start-up
- Night mode with IR camera

## Other suits · Related
Part of my [embedded & AI project collections](https://github.com/Sravan-tony/raspberry-pi-iot-projects): [Arduino](https://github.com/Sravan-tony/arduino-projects) · [Raspberry Pi & IoT](https://github.com/Sravan-tony/raspberry-pi-iot-projects) · [AI & ML](https://github.com/Sravan-tony/ai-ml-projects)

## License
MIT

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:C62828,50:8B0000,100:2B0000&height=80&section=footer" width="100%" alt="" />

</div>
