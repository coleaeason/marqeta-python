from enum import Enum


class PaymentDetailResponseMethod(str, Enum):
    ACH = "ACH"
    CASH = "CASH"
    CHECK = "CHECK"
    DEBIT = "DEBIT"
    SECURED_CARD = "SECURED_CARD"

    def __str__(self) -> str:
        return str(self.value)
