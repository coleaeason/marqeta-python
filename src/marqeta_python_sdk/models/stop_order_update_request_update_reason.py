from enum import Enum


class StopOrderUpdateRequestUpdateReason(str, Enum):
    CARDHOLDER_REQUEST = "CARDHOLDER_REQUEST"
    DURATION_CHANGED = "DURATION_CHANGED"
    ISSUED_IN_ERROR = "ISSUED_IN_ERROR"
    MERCHANT_RESOLVED = "MERCHANT_RESOLVED"

    def __str__(self) -> str:
        return str(self.value)
