from enum import Enum


class AccountTransactionResponseStatus(str, Enum):
    DECLINED = "DECLINED"
    ERROR = "ERROR"
    PENDING = "PENDING"
    POSTED = "POSTED"

    def __str__(self) -> str:
        return str(self.value)
