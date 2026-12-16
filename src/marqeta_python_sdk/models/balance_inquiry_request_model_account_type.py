from enum import Enum


class BalanceInquiryRequestModelAccountType(str, Enum):
    CHECKING = "checking"
    CREDIT = "credit"
    SAVINGS = "savings"

    def __str__(self) -> str:
        return str(self.value)
