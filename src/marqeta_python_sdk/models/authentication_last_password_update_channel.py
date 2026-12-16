from enum import Enum


class AuthenticationLastPasswordUpdateChannel(str, Enum):
    USER_CHANGE = "USER_CHANGE"
    USER_RESET = "USER_RESET"

    def __str__(self) -> str:
        return str(self.value)
