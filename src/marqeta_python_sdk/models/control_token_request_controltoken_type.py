from enum import Enum


class ControlTokenRequestControltokenType(str, Enum):
    REVEAL_PIN = "REVEAL_PIN"
    SET_PIN = "SET_PIN"

    def __str__(self) -> str:
        return str(self.value)
