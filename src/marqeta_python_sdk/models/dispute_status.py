from enum import Enum


class DisputeStatus(str, Enum):
    ACTIVE = "ACTIVE"
    AH_LOST = "AH_LOST"
    AH_WON = "AH_WON"
    REFUNDED = "REFUNDED"
    REVERSED = "REVERSED"

    def __str__(self) -> str:
        return str(self.value)
