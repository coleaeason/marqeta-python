from enum import Enum


class VisaClickToPayPaymentInstrumentType(str, Enum):
    CARD = "CARD"

    def __str__(self) -> str:
        return str(self.value)
