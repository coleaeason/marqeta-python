from enum import Enum


class ListStatementLedgerEntriesExpandItem(str, Enum):
    DETAILOBJECT = "detailObject"
    ORIGINALCURRENCY = "originalCurrency"

    def __str__(self) -> str:
        return str(self.value)
