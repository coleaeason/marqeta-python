from enum import Enum


class PaymentAllocationResponseBucket(str, Enum):
    FEES = "FEES"
    INTEREST = "INTEREST"
    PRINCIPAL = "PRINCIPAL"

    def __str__(self) -> str:
        return str(self.value)
