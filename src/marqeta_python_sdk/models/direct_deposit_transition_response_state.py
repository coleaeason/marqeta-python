from enum import Enum


class DirectDepositTransitionResponseState(str, Enum):
    APPLIED = "APPLIED"
    PENDING = "PENDING"
    REJECTED = "REJECTED"
    REVERSED = "REVERSED"

    def __str__(self) -> str:
        return str(self.value)
