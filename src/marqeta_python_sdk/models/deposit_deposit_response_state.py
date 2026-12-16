from enum import Enum


class DepositDepositResponseState(str, Enum):
    APPLIED = "APPLIED"
    PENDING = "PENDING"
    REJECTED = "REJECTED"
    REVERSED = "REVERSED"

    def __str__(self) -> str:
        return str(self.value)
