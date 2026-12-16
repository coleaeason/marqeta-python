from enum import Enum


class PaymentScheduleResponseAchSecCode(str, Enum):
    TEL = "TEL"
    WEB = "WEB"

    def __str__(self) -> str:
        return str(self.value)
