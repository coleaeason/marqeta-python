from enum import Enum


class AccountFeeResponseSubtype(str, Enum):
    ACCOUNT_OPENING_FEE = "ACCOUNT_OPENING_FEE"
    CASH_FEE = "CASH_FEE"
    UPGRADE_FEE = "UPGRADE_FEE"

    def __str__(self) -> str:
        return str(self.value)
