from classes.base_class import BaseClass

class DK(BaseClass):
    name = "DK"

    def get_default_rotation(self):
        return [
            "forward_dash",
            "slanted_balance",
            "twilight_dash",
            "rb_lb_combo",
            "back_rb_lb"
        ]

    def get_gap_closer(self):
        return "forward_dash"

    def get_escape(self):
        return "backstep"