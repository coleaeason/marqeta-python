from enum import Enum


class BaseAchRequestModelAccountType(str, Enum):
    CHECKING = "checking"
    CORPORATE = "corporate"
    LOAN = "loan"
    SAVINGS = "savings"

    def __str__(self) -> str:
        return str(self.value)
