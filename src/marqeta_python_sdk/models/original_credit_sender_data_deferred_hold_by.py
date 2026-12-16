from enum import Enum


class OriginalCreditSenderDataDeferredHoldBy(str, Enum):
    ABSENT = "absent"
    ORIGINATOR = "originator"
    PAYMENT = "payment"
    VISA = "visa"

    def __str__(self) -> str:
        return str(self.value)
