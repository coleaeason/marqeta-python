from enum import Enum


class ListStatementJournalEntriesExpandItem(str, Enum):
    DETAILOBJECT = "detailObject"
    ORIGINALCURRENCY = "originalCurrency"

    def __str__(self) -> str:
        return str(self.value)
