from enum import Enum


class ProductMinPaymentCalcFeeType(str, Enum):
    FOREIGN_TRANSACTION_FEE = "FOREIGN_TRANSACTION_FEE"
    LATE_PAYMENT_FEE = "LATE_PAYMENT_FEE"
    RETURNED_PAYMENT_FEE = "RETURNED_PAYMENT_FEE"

    def __str__(self) -> str:
        return str(self.value)
