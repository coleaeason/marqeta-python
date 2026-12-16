from enum import Enum


class PolicyRewardSettlementType(str, Enum):
    LIVE = "LIVE"
    STATEMENT = "STATEMENT"

    def __str__(self) -> str:
        return str(self.value)
