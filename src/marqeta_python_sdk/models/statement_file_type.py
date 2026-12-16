from enum import Enum


class StatementFileType(str, Enum):
    STATEMENT_PDF = "STATEMENT_PDF"

    def __str__(self) -> str:
        return str(self.value)
