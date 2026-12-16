from enum import Enum


class HoldIncreaseType(str, Enum):
    AMOUNT = "AMOUNT"
    PERCENT = "PERCENT"
    UP_TO_LIMIT = "UP_TO_LIMIT"

    def __str__(self) -> str:
        return str(self.value)
