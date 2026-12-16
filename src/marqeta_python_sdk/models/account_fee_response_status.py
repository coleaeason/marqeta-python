from enum import Enum


class AccountFeeResponseStatus(str, Enum):
    PENDING = "PENDING"
    POSTED = "POSTED"
    REVERSED = "REVERSED"

    def __str__(self) -> str:
        return str(self.value)
