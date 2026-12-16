from enum import Enum


class AdsPaymentCredentialsResponseType(str, Enum):
    BANK = "BANK"
    CARD = "CARD"

    def __str__(self) -> str:
        return str(self.value)
