from enum import Enum


class InterestOnGraceReactivationEnum(str, Enum):
    ACCRUE_FULL_CYCLE = "ACCRUE_FULL_CYCLE"
    ACCRUE_PAYMENT_DATE = "ACCRUE_PAYMENT_DATE"
    WAIVE = "WAIVE"

    def __str__(self) -> str:
        return str(self.value)
