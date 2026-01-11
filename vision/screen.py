import mss
import numpy as np

class ScreenGrabber:
    def __init__(self, monitor_index):
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[monitor_index]

    def grab(self):
        img = self.sct.grab(self.monitor)
        return np.array(img)[:, :, :3]
