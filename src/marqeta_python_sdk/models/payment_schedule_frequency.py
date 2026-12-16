from enum import Enum


class PaymentScheduleFrequency(str, Enum):
    MONTHLY = "MONTHLY"
    ONCE = "ONCE"

    def __str__(self) -> str:
        return str(self.value)
