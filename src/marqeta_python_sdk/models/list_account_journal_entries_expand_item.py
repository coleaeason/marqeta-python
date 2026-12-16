from enum import Enum


class ListAccountJournalEntriesExpandItem(str, Enum):
    DETAILOBJECT = "detailObject"
    ORIGINALCURRENCY = "originalCurrency"

    def __str__(self) -> str:
        return str(self.value)
