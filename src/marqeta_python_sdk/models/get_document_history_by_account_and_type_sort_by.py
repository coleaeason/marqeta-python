from enum import Enum


class GetDocumentHistoryByAccountAndTypeSortBy(str, Enum):
    EFFECTIVEDATE = "effectiveDate"
    VALUE_1 = "-effectiveDate"

    def __str__(self) -> str:
        return str(self.value)
