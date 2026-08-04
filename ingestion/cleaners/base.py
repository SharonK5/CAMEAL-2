from abc import ABC, abstractmethod


class CleaningResult:

    def __init__(
        self,
        text,
        changes=None,
    ):
        self.text = text
        self.changes = changes or []



class Cleaner(ABC):

    name = "base"


    @abstractmethod
    def clean(
        self,
        text,
        context,
    ):
        raise NotImplementedError
