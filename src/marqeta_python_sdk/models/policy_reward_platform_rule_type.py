from enum import Enum


class PolicyRewardPlatformRuleType(str, Enum):
    MULTIPLIER_PER_TRANSACTION = "MULTIPLIER_PER_TRANSACTION"
    SIGNUP_BONUS = "SIGNUP_BONUS"

    def __str__(self) -> str:
        return str(self.value)
