from enum import Enum


class CycleType(str, Enum):
    BEGINNING_REVOLVING = "BEGINNING_REVOLVING"
    END_REVOLVING = "END_REVOLVING"
    REVOLVING = "REVOLVING"
    TRANSACTING = "TRANSACTING"

    def __str__(self) -> str:
        return str(self.value)
