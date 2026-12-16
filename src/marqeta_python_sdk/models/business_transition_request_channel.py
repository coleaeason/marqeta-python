from enum import Enum


class BusinessTransitionRequestChannel(str, Enum):
    ADMIN = "ADMIN"
    API = "API"
    FRAUD = "FRAUD"
    IVR = "IVR"
    SYSTEM = "SYSTEM"

    def __str__(self) -> str:
        return str(self.value)
