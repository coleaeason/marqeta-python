from enum import Enum


class GetUserDirectDepositAccountsState(str, Enum):
    ACTIVE = "ACTIVE"
    LIMITED = "LIMITED"
    SUSPENDED = "SUSPENDED"
    TERMINATED = "TERMINATED"
    UNACTIVATED = "UNACTIVATED"
    UNSUPPORTED = "UNSUPPORTED"

    def __str__(self) -> str:
        return str(self.value)
