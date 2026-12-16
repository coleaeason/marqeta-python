from enum import Enum


class AccountNameVerificationModelRequestType(str, Enum):
    RECEIVER = "RECEIVER"
    SENDER = "SENDER"

    def __str__(self) -> str:
        return str(self.value)
