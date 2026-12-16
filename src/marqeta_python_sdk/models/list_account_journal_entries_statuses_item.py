from enum import Enum


class ListAccountJournalEntriesStatusesItem(str, Enum):
    PENDING = "PENDING"
    POSTED = "POSTED"

    def __str__(self) -> str:
        return str(self.value)
