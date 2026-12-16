from enum import Enum


class FeeRequestCategory(str, Enum):
    REALTIME = "REALTIME"
    STANDALONE = "STANDALONE"

    def __str__(self) -> str:
        return str(self.value)
