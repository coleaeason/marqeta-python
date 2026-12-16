from enum import Enum


class OriginalCreditFundingSource(str, Enum):
    ACH = "ACH"
    CASH = "CASH"
    CHECK = "CHECK"
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"
    DEPOSIT_ACCOUNT = "DEPOSIT_ACCOUNT"
    MOBILE_MONEY_ACCOUNT = "MOBILE_MONEY_ACCOUNT"
    NON_VISA_CREDIT = "NON_VISA_CREDIT"
    PREPAID = "PREPAID"

    def __str__(self) -> str:
        return str(self.value)
