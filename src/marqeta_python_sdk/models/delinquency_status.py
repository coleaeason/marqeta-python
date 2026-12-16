from enum import Enum


class DelinquencyStatus(str, Enum):
    CURRENT = "CURRENT"
    DELINQUENT = "DELINQUENT"

    def __str__(self) -> str:
        return str(self.value)
