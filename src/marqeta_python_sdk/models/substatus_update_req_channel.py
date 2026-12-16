from enum import Enum


class SubstatusUpdateReqChannel(str, Enum):
    ADMIN = "ADMIN"
    API = "API"
    FRAUD = "FRAUD"
    SYSTEM = "SYSTEM"

    def __str__(self) -> str:
        return str(self.value)
