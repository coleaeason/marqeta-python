from enum import Enum


class CardholderNoteResponseModelCreatedByUserRole(str, Enum):
    ADMIN = "ADMIN"
    BANK_ADMIN = "BANK_ADMIN"
    BANK_USER = "BANK_USER"
    MARQETA_ADMIN = "MARQETA_ADMIN"
    MARQETA_PD = "MARQETA_PD"
    USER = "USER"

    def __str__(self) -> str:
        return str(self.value)
