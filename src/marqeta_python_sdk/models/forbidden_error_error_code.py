from enum import Enum


class ForbiddenErrorErrorCode(str, Enum):
    VALUE_0 = "403"

    def __str__(self) -> str:
        return str(self.value)
