from enum import Enum


class OriginalCreditSenderDataSenderAccountType(str, Enum):
    BANK_ACCOUNT_NUMBER_AND_IDENTIFICATION_CODE = "bank_account_number_and_identification_code"
    CARD_ACCOUNT = "card_account"
    EMAIL = "email"
    IBAN = "iban"
    OTHER = "other"
    PHONE_NUMBER = "phone_number"
    RTN_BANK_ACCOUNT = "rtn_bank_account"
    SOCIAL_NETWORK_ID = "social_network_id"
    WALLET_ID = "wallet_id"

    def __str__(self) -> str:
        return str(self.value)
