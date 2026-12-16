from enum import Enum


class AccountFundingReceiverAccountType(str, Enum):
    BANK_ACCOUNT_NUMBER_AND_BANK_IDENTIFICATION_CODE = "BANK_ACCOUNT_NUMBER_AND_BANK_IDENTIFICATION_CODE"
    CARD_ACCOUNT = "CARD_ACCOUNT"
    EMAIL = "EMAIL"
    IBAN = "IBAN"
    OTHER = "OTHER"
    PHONE_NUMBER = "PHONE_NUMBER"
    RTN_BANK_ACCOUNT = "RTN_BANK_ACCOUNT"
    SOCIAL_NETWORK_ID = "SOCIAL_NETWORK_ID"
    WALLET_ID = "WALLET_ID"

    def __str__(self) -> str:
        return str(self.value)
