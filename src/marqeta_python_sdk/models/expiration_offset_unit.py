from enum import Enum


class ExpirationOffsetUnit(str, Enum):
    DAYS = "DAYS"
    HOURS = "HOURS"
    MINUTES = "MINUTES"
    MONTHS = "MONTHS"
    SECONDS = "SECONDS"
    YEARS = "YEARS"

    def __str__(self) -> str:
        return str(self.value)
