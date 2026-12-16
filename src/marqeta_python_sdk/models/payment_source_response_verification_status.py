from enum import Enum


class PaymentSourceResponseVerificationStatus(str, Enum):
    ACH_VERIFIED = "ACH_VERIFIED"
    PENDING = "PENDING"

    def __str__(self) -> str:
        return str(self.value)
