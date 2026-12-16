from enum import Enum


class AdsGetReportStatusResponseStatus(str, Enum):
    COMPLETED = "COMPLETED"
    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"

    def __str__(self) -> str:
        return str(self.value)
