from enum import Enum


class AdsGetReportStatusResponseReportType(str, Enum):
    DIRECTORY_STATUS = "DIRECTORY_STATUS"
    PAYMENT_CREDENTIAL_DETAILS = "PAYMENT_CREDENTIAL_DETAILS"
    PLATFORM_REQUESTS = "PLATFORM_REQUESTS"

    def __str__(self) -> str:
        return str(self.value)
