from enum import Enum


class ResendWebhookEventEventType(str, Enum):
    ACCOUNTSIGNUPBONUS = "accountsignupbonus"
    ACCOUNTSTATEMENT = "accountstatement"
    ACCOUNTTRANSITION = "accounttransition"
    DELINQUENCYTRANSITION = "delinquencytransition"
    JOURNALENTRY = "journalentry"
    LEDGERENTRY = "ledgerentry"
    PAYMENTREMINDERS = "paymentreminders"
    PAYMENTTRANSITION = "paymenttransition"
    SUBSTATUS = "substatus"

    def __str__(self) -> str:
        return str(self.value)
