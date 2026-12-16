from enum import Enum


class PeriodicFeeScheduleType(str, Enum):
    ANNUAL_FEE = "ANNUAL_FEE"
    MONTHLY_FEE = "MONTHLY_FEE"

    def __str__(self) -> str:
        return str(self.value)
