class BaseClass:
    name = "base"

    def get_default_rotation(self):
        raise NotImplementedError

    def get_gap_closer(self):
        raise NotImplementedError

    def get_escape(self):
        raise NotImplementedError
