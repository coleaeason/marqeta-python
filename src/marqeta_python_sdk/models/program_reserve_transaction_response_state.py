from enum import Enum


class ProgramReserveTransactionResponseState(str, Enum):
    COMPLETE = "COMPLETE"
    PENDING = "PENDING"

    def __str__(self) -> str:
        return str(self.value)
