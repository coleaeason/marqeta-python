from enum import Enum


class OriginalCreditSenderDataFundingSource(str, Enum):
    ACH = "ach"
    CASH = "cash"
    CHECK = "check"
    CREDIT = "credit"
    DEBIT = "debit"
    DEPOSIT_ACCOUNT = "deposit_account"
    MOBILE_MONEY_PAYMENT = "mobile_money_payment"
    NON_VISA_CREDIT = "non_visa_credit"
    PREPAID = "prepaid"

    def __str__(self) -> str:
        return str(self.value)
