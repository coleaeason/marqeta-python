from enum import Enum


class PolicyRewardAccrualType(str, Enum):
    DEFAULT = "DEFAULT"
    PAYMENT = "PAYMENT"

    def __str__(self) -> str:
        return str(self.value)
