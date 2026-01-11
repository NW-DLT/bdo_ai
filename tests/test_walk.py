import time
from vision.screen import ScreenGrabber
from control.keyboard import walk_forward

print("▶ Test started")

screen = ScreenGrabber(monitor_index=1)

# 1. Проверяем, что кадр реально получаем
frame = screen.grab()
print("▶ Frame captured:", frame.shape)

# 2. Даём тебе 2 секунды кликнуть в окно игры
print("▶ Click on BDO window NOW")
time.sleep(2)

# 3. Движение
walk_forward(3)

print("▶ Test finished")
