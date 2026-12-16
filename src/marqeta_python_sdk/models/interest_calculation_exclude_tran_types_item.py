from enum import Enum


class InterestCalculationExcludeTranTypesItem(str, Enum):
    ANNUAL_FEE = "ANNUAL_FEE"
    CASH_BACK_STATEMENT_CREDIT = "CASH_BACK_STATEMENT_CREDIT"
    FOREIGN_TRANSACTION_FEE = "FOREIGN_TRANSACTION_FEE"
    LATE_PAYMENT_FEE = "LATE_PAYMENT_FEE"
    MONTHLY_FEE = "MONTHLY_FEE"
    RETURNED_PAYMENT_FEE = "RETURNED_PAYMENT_FEE"

    def __str__(self) -> str:
        return str(self.value)
