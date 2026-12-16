from enum import Enum


class VelocityControlUpdateRequestVelocityWindow(str, Enum):
    DAY = "DAY"
    LIFETIME = "LIFETIME"
    MONTH = "MONTH"
    QUARTER = "QUARTER"
    TRANSACTION = "TRANSACTION"
    WEEK = "WEEK"
    YEAR = "YEAR"

    def __str__(self) -> str:
        return str(self.value)
