from enum import Enum


class AccountAdjustmentResponseSourceAccountType(str, Enum):
    MQ_RESERVE = "MQ_RESERVE"
    NETWORK = "NETWORK"
    PROGRAM_FUNDING = "PROGRAM_FUNDING"
    SPONSOR_BANK = "SPONSOR_BANK"

    def __str__(self) -> str:
        return str(self.value)
