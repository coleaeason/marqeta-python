from enum import Enum


class PolicyFeeForeignTransactionDefaultMethod(str, Enum):
    PERCENTAGE = "PERCENTAGE"

    def __str__(self) -> str:
        return str(self.value)
