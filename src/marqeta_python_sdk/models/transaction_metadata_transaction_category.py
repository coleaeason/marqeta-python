from enum import Enum


class TransactionMetadataTransactionCategory(str, Enum):
    AIRLINE = "AIRLINE"
    ATM = "ATM"
    AUTO_RENTAL = "AUTO_RENTAL"
    BILL_PAY = "BILL_PAY"
    EXTENDED_AUTHORIZATION = "EXTENDED_AUTHORIZATION"
    HEALTH_CARE = "HEALTH_CARE"
    HOSPITALIZATION_COLLEGE = "HOSPITALIZATION_COLLEGE"
    HOTEL = "HOTEL"
    PAYMENT = "PAYMENT"
    PHONE_MAIL_ECOMMERCE = "PHONE_MAIL_ECOMMERCE"
    RESTAURANT = "RESTAURANT"
    RETAIL_SALE = "RETAIL_SALE"
    TRANSIT = "TRANSIT"

    def __str__(self) -> str:
        return str(self.value)
