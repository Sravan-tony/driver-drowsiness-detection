"""Eye and mouth aspect ratios from MediaPipe Face Mesh landmarks."""
import numpy as np

LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]
MOUTH = [78, 81, 13, 311, 308, 402, 14, 178]


def eye_aspect_ratio(p: np.ndarray) -> float:
    """p: 6x2 points (corner, top1, top2, corner, bottom2, bottom1). Open eye ≈ 0.3, closed < 0.2."""
    vertical = np.linalg.norm(p[1] - p[5]) + np.linalg.norm(p[2] - p[4])
    return float(vertical / (2 * np.linalg.norm(p[0] - p[3])))


def mouth_aspect_ratio(p: np.ndarray) -> float:
    """p: 8x2 inner-lip points. Closed ≈ 0.0–0.1, yawn > 0.6."""
    vertical = np.linalg.norm(p[1] - p[7]) + np.linalg.norm(p[2] - p[6]) + np.linalg.norm(p[3] - p[5])
    return float(vertical / (2 * np.linalg.norm(p[0] - p[4])))
