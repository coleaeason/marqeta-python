from enum import Enum


class StatementInterestChargeAprType(str, Enum):
    GO_TO = "GO_TO"

    def __str__(self) -> str:
        return str(self.value)
