from enum import Enum


class RefundType(str, Enum):
    CREDIT_BALANCE_REFUND = "CREDIT_BALANCE_REFUND"
    PAYMENT_REFUND = "PAYMENT_REFUND"

    def __str__(self) -> str:
        return str(self.value)
