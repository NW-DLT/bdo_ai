import cv2
import numpy as np
from config.settings import HP_BAR_REGION

def detect_hp_percent(frame):
    x1, y1, x2, y2 = HP_BAR_REGION
    hp_bar = frame[y1:y2, x1:x2]

    # красный цвет HP
    mask = cv2.inRange(hp_bar, (0, 0, 120), (80, 80, 255))
    filled = cv2.countNonZero(mask)
    total = hp_bar.shape[0] * hp_bar.shape[1]

    return filled / total
