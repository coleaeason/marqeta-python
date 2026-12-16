from enum import Enum


class FeeUpdateRequestCategory(str, Enum):
    REALTIME = "REALTIME"
    STANDALONE = "STANDALONE"

    def __str__(self) -> str:
        return str(self.value)
