from enum import Enum


class TransactionMetadataPaymentChannel(str, Enum):
    ATM = "ATM"
    ECOMMERCE = "ECOMMERCE"
    MAIL = "MAIL"
    MOTO = "MOTO"
    OTHER = "OTHER"
    PHONE = "PHONE"

    def __str__(self) -> str:
        return str(self.value)
