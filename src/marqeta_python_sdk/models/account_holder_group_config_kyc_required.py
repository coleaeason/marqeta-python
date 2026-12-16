from enum import Enum


class AccountHolderGroupConfigKycRequired(str, Enum):
    ALWAYS = "ALWAYS"
    CONDITIONAL = "CONDITIONAL"
    NEVER = "NEVER"

    def __str__(self) -> str:
        return str(self.value)
