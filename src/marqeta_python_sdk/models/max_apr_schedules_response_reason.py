from enum import Enum


class MaxAPRSchedulesResponseReason(str, Enum):
    HARDSHIP = "HARDSHIP"
    MLA = "MLA"
    SCRA = "SCRA"

    def __str__(self) -> str:
        return str(self.value)
