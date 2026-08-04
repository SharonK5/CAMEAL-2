from .base import BaseMemory


class PreferenceMemory(BaseMemory):

    def __init__(self):

        self.preferences = {}


    def set_preference(
        self,
        key,
        value
    ):

        self.preferences[key] = value


    def get_preference(
        self,
        key,
        default=None
    ):

        return self.preferences.get(
            key,
            default
        )
