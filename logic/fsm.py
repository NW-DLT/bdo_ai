from logic.state import State
from control.keyboard import move_forward, attack

class FSM:
    def __init__(self):
        self.state = State.SEARCH

    def update(self, hp_percent):
        if self.state == State.SEARCH:
            move_forward(0.3)
            self.state = State.ATTACK

        elif self.state == State.ATTACK:
            attack()
            if hp_percent < 0.3:
                self.state = State.IDLE

        elif self.state == State.IDLE:
            pass
