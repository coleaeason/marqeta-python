from enum import Enum


class InternalServerErrorErrorCode(str, Enum):
    VALUE_0 = "500"

    def __str__(self) -> str:
        return str(self.value)
