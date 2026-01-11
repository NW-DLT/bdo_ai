import time
import os
from vision.screen import ScreenGrabber

print("PID:", os.getpid())
print("▶ BDO AI started")

screen = ScreenGrabber(monitor_index=1)

# просто проверяем, что кадры реально захватываются
for i in range(3):
    frame = screen.grab()
    print(f"▶ Frame {i}: shape = {frame.shape}")
    time.sleep(0.2)

print("▶ Capture OK, entering loop")

while True:
    frame = screen.grab()
    # тут позже будет анализ HP / логика
    time.sleep(0.03)  # ~30 FPS
