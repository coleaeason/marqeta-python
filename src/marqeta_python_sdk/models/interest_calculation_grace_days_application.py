from enum import Enum


class InterestCalculationGraceDaysApplication(str, Enum):
    NEXT_CYCLE_DATE = "NEXT_CYCLE_DATE"

    def __str__(self) -> str:
        return str(self.value)
