from enum import Enum


class ListAccountLedgerEntriesExpandItem(str, Enum):
    DETAILOBJECT = "detailObject"
    ORIGINALCURRENCY = "originalCurrency"

    def __str__(self) -> str:
        return str(self.value)
