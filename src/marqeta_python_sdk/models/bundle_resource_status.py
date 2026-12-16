from enum import Enum


class BundleResourceStatus(str, Enum):
    ACTIVE = "ACTIVE"
    APPROVED = "APPROVED"
    ARCHIVED = "ARCHIVED"
    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    REJECTED = "REJECTED"
    SENT_FOR_REVISION = "SENT_FOR_REVISION"

    def __str__(self) -> str:
        return str(self.value)
