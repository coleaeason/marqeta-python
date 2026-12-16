from enum import Enum


class ListAccountJournalEntriesSortBy(str, Enum):
    CREATEDTIME = "createdTime"
    IMPACTTIME = "impactTime"
    VALUE_1 = "-createdTime"
    VALUE_3 = "-impactTime"

    def __str__(self) -> str:
        return str(self.value)
