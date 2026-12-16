from enum import Enum


class VelocityControlRequestVelocityWindow(str, Enum):
    DAY = "DAY"
    LIFETIME = "LIFETIME"
    MONTH = "MONTH"
    TRANSACTION = "TRANSACTION"
    WEEK = "WEEK"

    def __str__(self) -> str:
        return str(self.value)
