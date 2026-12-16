from enum import Enum


class NetworkFeeModelCreditDebit(str, Enum):
    C = "C"
    D = "D"

    def __str__(self) -> str:
        return str(self.value)
