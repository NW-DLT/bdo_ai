import pydirectinput
import time

pydirectinput.PAUSE = 0

def walk_forward(duration=3.0):
    print("▶ Walking forward")
    pydirectinput.keyDown('w')
    time.sleep(duration)
    pydirectinput.keyUp('w')
    print("▶ Stop walking")
