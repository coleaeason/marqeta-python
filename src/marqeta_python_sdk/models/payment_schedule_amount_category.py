from enum import Enum


class PaymentScheduleAmountCategory(str, Enum):
    CURRENT_BALANCE = "CURRENT_BALANCE"
    FIXED = "FIXED"
    MINIMUM_PAYMENT = "MINIMUM_PAYMENT"
    REMAINING_STATEMENT_BALANCE = "REMAINING_STATEMENT_BALANCE"

    def __str__(self) -> str:
        return str(self.value)
