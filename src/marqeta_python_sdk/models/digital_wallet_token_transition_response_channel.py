from enum import Enum


class DigitalWalletTokenTransitionResponseChannel(str, Enum):
    ADMIN = "ADMIN"
    API = "API"
    DIGITAL_WALLET = "DIGITAL_WALLET"
    FRAUD = "FRAUD"
    IVR = "IVR"
    SYSTEM = "SYSTEM"
    TOKEN_SERVICE_PROVIDER = "TOKEN_SERVICE_PROVIDER"
    TOKEN_SERVICE_PROVIDER_API = "TOKEN_SERVICE_PROVIDER_API"

    def __str__(self) -> str:
        return str(self.value)
