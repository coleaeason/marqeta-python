from enum import Enum


class OrignalcreditRequestModelType(str, Enum):
    ACCOUNT_TO_ACCOUNT = "account_to_account"
    BILL_PAYMENT = "bill_payment"
    BUSINESS_TO_BUSINESS = "business_to_business"
    CARD_BILL_PAYMENT = "card_bill_payment"
    CASH_CLAIM = "cash_claim"
    CASH_IN = "cash_in"
    CASH_OUT = "cash_out"
    DISBURSEMENT = "disbursement"
    FACE_TO_FACE_MERCHANT_PAYMENT = "face_to_face_merchant_payment"
    GAMBLING_PAYOUT = "gambling_payout"
    GOVERNMENT_DISBURSEMENT = "government_disbursement"
    GOVERNMENT_PAYMENT = "government_payment"
    LOYALTY = "loyalty"
    MERCHANT_DISBURSEMENT = "merchant_disbursement"
    MOBILE_AIR_TIME_PAYMENT = "mobile_air_time_payment"
    MONEY_TRANSFER_BY_BANK = "money_transfer_by_bank"
    MONEY_TRANSFER_BY_MERCHANT = "money_transfer_by_merchant"
    ONLINE_GAMBLING_PAYOUT = "online_gambling_payout"
    PAYMENTS_GOODS_SERVICES = "payments_goods_services"
    PENSION_DISBURSEMENT = "pension_disbursement"
    PERSON_TO_PERSON = "person_to_person"
    PREPAID = "prepaid"
    PREPAID_LOADS = "prepaid_loads"
    PURCHASE_REPAYMENT = "purchase_repayment"
    VISA_ACCEPT = "visa_accept"
    WALLET_TRANSFER = "wallet_transfer"

    def __str__(self) -> str:
        return str(self.value)
