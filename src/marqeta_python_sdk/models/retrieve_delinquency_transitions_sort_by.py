from enum import Enum


class RetrieveDelinquencyTransitionsSortBy(str, Enum):
    IMPACTTIME = "impactTime"
    VALUE_1 = "-impactTime"

    def __str__(self) -> str:
        return str(self.value)
