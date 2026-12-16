from enum import Enum


class UnauthorizedErrorErrorCode(str, Enum):
    VALUE_0 = "401"

    def __str__(self) -> str:
        return str(self.value)
