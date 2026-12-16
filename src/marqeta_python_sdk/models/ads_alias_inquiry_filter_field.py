from enum import Enum


class AdsAliasInquiryFilterField(str, Enum):
    DIRECTORY_NAME = "DIRECTORY_NAME"
    ENTITY_ID = "ENTITY_ID"
    EXCLUDED_DIRECTORY_NAME = "EXCLUDED_DIRECTORY_NAME"

    def __str__(self) -> str:
        return str(self.value)
