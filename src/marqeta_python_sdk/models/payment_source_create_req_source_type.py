from enum import Enum


class PaymentSourceCreateReqSourceType(str, Enum):
    CHECKING = "CHECKING"
    EXTERNAL = "EXTERNAL"
    OTHER = "OTHER"
    SAVINGS = "SAVINGS"
    SECURED_ACCOUNT_FUND = "SECURED_ACCOUNT_FUND"

    def __str__(self) -> str:
        return str(self.value)
