import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drowsiness.metrics import eye_aspect_ratio, mouth_aspect_ratio  # noqa: E402
from drowsiness.monitor import DrowsinessMonitor  # noqa: E402


def eye(height):
    # corners 30 px apart, lids `height` px apart
    return np.array([[0, 0], [10, -height / 2], [20, -height / 2], [30, 0], [20, height / 2], [10, height / 2]], float)


def test_ear_open_vs_closed():
    assert eye_aspect_ratio(eye(10)) > 0.3
    assert eye_aspect_ratio(eye(2)) < 0.1


def test_mar_closed_mouth_is_zero():
    p = np.array([[0, 0], [10, 0], [20, 0], [30, 0], [40, 0], [30, 0], [20, 0], [10, 0]], float)
    assert mouth_aspect_ratio(p) == 0


def test_short_blink_is_not_an_alert():
    m = DrowsinessMonitor(closed_seconds=1.5)
    assert m.update(0.0, 0.1, 0) is None
    assert m.update(0.3, 0.1, 0) is None
    assert m.update(0.4, 0.3, 0) is None      # eyes open again


def test_eyes_closed_long_enough_alerts():
    m = DrowsinessMonitor(closed_seconds=1.5)
    m.update(0.0, 0.1, 0)
    assert m.update(1.0, 0.1, 0) is None
    assert m.update(1.6, 0.1, 0) == "eyes_closed"


def test_three_yawns_alert_and_expire():
    m = DrowsinessMonitor(yawn_limit=3, yawn_window_s=60)
    for t in (0, 10, 20):
        m.update(t, 0.3, 0.8)          # yawn starts
        m.update(t + 2, 0.3, 0.1)      # yawn ends
    assert m.update(25, 0.3, 0.8) == "yawning"
    assert m.update(200, 0.3, 0.1) is None   # old yawns expired
