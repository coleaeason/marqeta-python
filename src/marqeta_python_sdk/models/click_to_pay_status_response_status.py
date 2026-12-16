from enum import Enum


class ClickToPayStatusResponseStatus(str, Enum):
    FAILED = "FAILED"
    RECEIVED = "RECEIVED"
    SUCCESS = "SUCCESS"

    def __str__(self) -> str:
        return str(self.value)
