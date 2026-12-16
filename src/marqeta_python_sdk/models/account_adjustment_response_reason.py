from enum import Enum


class AccountAdjustmentResponseReason(str, Enum):
    DISPUTE = "DISPUTE"
    DISPUTE_RESOLUTION = "DISPUTE_RESOLUTION"
    OTHER = "OTHER"
    RETURNED_OR_CANCELED_PAYMENT = "RETURNED_OR_CANCELED_PAYMENT"

    def __str__(self) -> str:
        return str(self.value)
