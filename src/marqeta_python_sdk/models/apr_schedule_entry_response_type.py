from enum import Enum


class AprScheduleEntryResponseType(str, Enum):
    FIXED = "FIXED"
    VARIABLE = "VARIABLE"

    def __str__(self) -> str:
        return str(self.value)
