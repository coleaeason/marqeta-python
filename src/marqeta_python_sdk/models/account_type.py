from enum import Enum


class AccountType(str, Enum):
    BUSINESS = "BUSINESS"
    CONSUMER = "CONSUMER"

    def __str__(self) -> str:
        return str(self.value)
