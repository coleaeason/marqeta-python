from enum import Enum


class DirectDepositAccountTransitionRequestChannel(str, Enum):
    ADMIN = "ADMIN"
    API = "API"
    FRAUD = "FRAUD"
    IVR = "IVR"
    NETWORK = "NETWORK"
    PROD_SUPPORT = "PROD_SUPPORT"
    SYSTEM = "SYSTEM"
    UNSUPPORTED = "UNSUPPORTED"

    def __str__(self) -> str:
        return str(self.value)
