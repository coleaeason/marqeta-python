from enum import Enum


class VelocityWindow(str, Enum):
    MONTH = "MONTH"

    def __str__(self) -> str:
        return str(self.value)
