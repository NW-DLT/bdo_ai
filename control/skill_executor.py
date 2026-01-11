import yaml
import time

class SkillExecutor:
    def __init__(self, primitives, yaml_path):
        # читаем YAML безопасно с BOM и кириллицей
        with open(yaml_path, "r", encoding="cp1251") as f:
            self.skills = yaml.safe_load(f)
        self.p = primitives

    def use(self, skill_name):
        if skill_name not in self.skills:
            print(f"[WARN] Skill '{skill_name}' not found in yaml")
            return

        print(f"▶ Using skill: {skill_name}")
        for step in self.skills[skill_name]["sequence"]:
            duration = step.get("duration", 0)
            direction = step.get("direction", None)

            # ===== Несколько кнопок одновременно =====
            if "buttons" in step:
                for btn in step["buttons"]:
                    getattr(self.p, btn)(press_only=True, direction=direction)
                time.sleep(duration)
                for btn in step["buttons"]:
                    getattr(self.p, btn)(release_only=True, direction=direction)

            # ===== Одно действие =====
            elif "input" in step:
                action = step["input"]
                getattr(self.p, action)(duration, direction)

            # ===== Предупреждение, если нет input или buttons =====
            else:
                print(f"[WARN] Step has neither 'input' nor 'buttons': {step}")
