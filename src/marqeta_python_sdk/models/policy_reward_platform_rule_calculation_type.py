from enum import Enum


class PolicyRewardPlatformRuleCalculationType(str, Enum):
    PER_TRANSACTION = "PER_TRANSACTION"
    SPEND_BALANCE = "SPEND_BALANCE"

    def __str__(self) -> str:
        return str(self.value)
