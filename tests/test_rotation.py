import time
import vgamepad as vg

from classes.DK import DK
from control.Primitives import Primitives
from control.skill_executor import SkillExecutor

print("▶ DK rotation test")
print("▶ Focus BDO window NOW")

time.sleep(4)

pad = vg.VX360Gamepad()
primitives = Primitives(pad)
skills = SkillExecutor(primitives, "skills/dk.yaml")
dk = DK()

for skill_name in dk.get_default_rotation():
    print(f"▶ Executing: {skill_name}")
    skills.use(skill_name)
    time.sleep(0.5)

print("▶ Rotation finished")
