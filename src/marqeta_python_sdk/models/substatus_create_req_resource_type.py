from enum import Enum


class SubstatusCreateReqResourceType(str, Enum):
    ACCOUNT = "ACCOUNT"
    BUSINESS = "BUSINESS"
    USER = "USER"

    def __str__(self) -> str:
        return str(self.value)
