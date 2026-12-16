from enum import Enum


class DirectDepositTransitionRequestChannel(str, Enum):
    API = "API"
    PROD_SUPPORT = "PROD_SUPPORT"
    SYSTEM = "SYSTEM"

    def __str__(self) -> str:
        return str(self.value)
