from enum import Enum


class StatementPaymentWarningDisclosure(str, Enum):
    NEGATIVE_OR_NO_AMORTIZATION = "NEGATIVE_OR_NO_AMORTIZATION"
    NO_LIFETIME_REPAYMENT = "NO_LIFETIME_REPAYMENT"

    def __str__(self) -> str:
        return str(self.value)
