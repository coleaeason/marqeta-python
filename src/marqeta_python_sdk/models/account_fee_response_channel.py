from enum import Enum


class AccountFeeResponseChannel(str, Enum):
    API = "API"
    SYSTEM = "SYSTEM"

    def __str__(self) -> str:
        return str(self.value)
