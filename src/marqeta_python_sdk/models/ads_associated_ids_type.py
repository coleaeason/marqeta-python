from enum import Enum


class AdsAssociatedIdsType(str, Enum):
    ALIAS = "ALIAS"
    PAYMENT_CREDENTIAL = "PAYMENT_CREDENTIAL"

    def __str__(self) -> str:
        return str(self.value)
