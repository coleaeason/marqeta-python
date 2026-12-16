from enum import Enum


class TransactionObjectState(str, Enum):
    CLEARED = "CLEARED"
    COMPLETION = "COMPLETION"
    DECLINED = "DECLINED"
    ERROR = "ERROR"
    PENDING = "PENDING"

    def __str__(self) -> str:
        return str(self.value)
