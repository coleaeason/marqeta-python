from enum import Enum


class CardGroupMerchantScopeScope(str, Enum):
    MCC = "mcc"
    MCC_GROUP = "mcc_group"

    def __str__(self) -> str:
        return str(self.value)
