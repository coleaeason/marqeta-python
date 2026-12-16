from enum import Enum


class PolicyType(str, Enum):
    ALL = "ALL"
    APR = "APR"
    DOCUMENT = "DOCUMENT"
    FEE = "FEE"
    OFFER = "OFFER"
    PRODUCT = "PRODUCT"
    REWARD = "REWARD"

    def __str__(self) -> str:
        return str(self.value)
