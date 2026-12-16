from enum import Enum


class VelocityControlBalanceResponseVelocityWindow(str, Enum):
    DAY = "DAY"
    LIFETIME = "LIFETIME"
    MONTH = "MONTH"
    TRANSACTION = "TRANSACTION"
    WEEK = "WEEK"

    def __str__(self) -> str:
        return str(self.value)
