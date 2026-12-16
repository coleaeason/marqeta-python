from enum import Enum


class AccountFeeReqType(str, Enum):
    ACCOUNT_FEE = "ACCOUNT_FEE"
    RETURNED_PAYMENT_FEE = "RETURNED_PAYMENT_FEE"

    def __str__(self) -> str:
        return str(self.value)
