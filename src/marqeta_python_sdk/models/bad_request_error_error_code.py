from enum import Enum


class BadRequestErrorErrorCode(str, Enum):
    VALUE_0 = "400"

    def __str__(self) -> str:
        return str(self.value)
