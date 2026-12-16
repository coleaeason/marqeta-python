from enum import Enum


class StatementPaymentWarningType(str, Enum):
    MIN_PAYMENT = "MIN_PAYMENT"
    VALUE_1 = "3_YEAR"

    def __str__(self) -> str:
        return str(self.value)
