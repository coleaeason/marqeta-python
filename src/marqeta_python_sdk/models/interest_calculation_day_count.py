from enum import Enum


class InterestCalculationDayCount(str, Enum):
    ACTUAL = "ACTUAL"

    def __str__(self) -> str:
        return str(self.value)
