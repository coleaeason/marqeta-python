from enum import Enum


class CardSecurityCodeVerificationType(str, Enum):
    CVV1 = "CVV1"
    CVV2 = "CVV2"
    DCVV = "DCVV"
    ICVV = "ICVV"

    def __str__(self) -> str:
        return str(self.value)
