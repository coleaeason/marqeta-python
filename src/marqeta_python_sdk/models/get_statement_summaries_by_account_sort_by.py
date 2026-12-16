from enum import Enum


class GetStatementSummariesByAccountSortBy(str, Enum):
    CREATEDTIME = "createdTime"
    VALUE_1 = "-createdTime"

    def __str__(self) -> str:
        return str(self.value)
