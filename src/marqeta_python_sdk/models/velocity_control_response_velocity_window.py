from enum import Enum


class VelocityControlResponseVelocityWindow(str, Enum):
    DAY = "DAY"
    LIFETIME = "LIFETIME"
    MONTH = "MONTH"
    TRANSACTION = "TRANSACTION"
    WEEK = "WEEK"

    def __str__(self) -> str:
        return str(self.value)
