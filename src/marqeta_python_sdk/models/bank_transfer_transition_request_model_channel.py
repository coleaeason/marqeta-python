from enum import Enum


class BankTransferTransitionRequestModelChannel(str, Enum):
    ADMIN = "ADMIN"
    API = "API"
    SYSTEM = "SYSTEM"

    def __str__(self) -> str:
        return str(self.value)
