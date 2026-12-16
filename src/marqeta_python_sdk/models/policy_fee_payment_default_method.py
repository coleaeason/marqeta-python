from enum import Enum


class PolicyFeePaymentDefaultMethod(str, Enum):
    FLAT = "FLAT"

    def __str__(self) -> str:
        return str(self.value)
