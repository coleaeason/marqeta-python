from enum import Enum


class CardholderVerificationVerificationMethod(str, Enum):
    BIOMETRIC = "Biometric"

    def __str__(self) -> str:
        return str(self.value)
