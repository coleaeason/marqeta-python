from enum import Enum


class StatementPaymentWarningPeriodType(str, Enum):
    MONTH = "MONTH"
    YEAR = "YEAR"

    def __str__(self) -> str:
        return str(self.value)
