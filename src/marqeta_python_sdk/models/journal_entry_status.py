from enum import Enum


class JournalEntryStatus(str, Enum):
    CLEARED = "CLEARED"
    DECLINED = "DECLINED"
    ERROR = "ERROR"
    PENDING = "PENDING"
    POSTED = "POSTED"

    def __str__(self) -> str:
        return str(self.value)
