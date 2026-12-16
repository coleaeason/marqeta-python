from enum import Enum


class ListPaymentsSortBy(str, Enum):
    LASTMODIFIEDTIME = "lastModifiedTime"
    VALUE_1 = "-lastModifiedTime"

    def __str__(self) -> str:
        return str(self.value)
