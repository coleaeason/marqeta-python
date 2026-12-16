from enum import Enum


class PolicyRewardConversionType(str, Enum):
    STATEMENT_CREDIT = "STATEMENT_CREDIT"

    def __str__(self) -> str:
        return str(self.value)
