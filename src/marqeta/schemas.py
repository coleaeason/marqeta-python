from __future__ import annotations

import inspect
import typing
import decimal
import enum

import pydantic


class ACHListResponse(pydantic.BaseModel):
    count: int
    data: list["BaseAchResponseModel"]
    end_index: int
    is_more: bool
    start_index: int


class ATCInformationModel(pydantic.BaseModel):
    atc_discrepancy_indicator: str
    atc_discrepancy_value: float
    atc_value: float


class AcceptedCountriesListResponse(pydantic.BaseModel):
    count: int
    data: list["AcceptedCountriesModel"]
    end_index: int
    is_more: bool
    start_index: int


class AccountAdjustmentPage(pydantic.BaseModel):
    count: int
    data: list["AccountAdjustmentResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AccountAdjustmentReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    external_adjustment_id: typing.Optional[str] = None
    note: typing.Optional[str] = None
    original_ledger_entry_token: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    source_account_type: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AccountAdjustmentResponse(pydantic.BaseModel):
    account_token: str
    adjustment_detail_object: typing.Optional[dict[str, typing.Any]] = None
    amount: float
    created_time: typing.Optional[str] = None
    currency_code: "CurrencyCode"
    description: str
    detail_token: typing.Optional[str] = None
    external_adjustment_id: typing.Optional[str] = None
    note: typing.Optional[str] = None
    original_ledger_entry_token: typing.Optional[str] = None
    reason: str
    related_detail_object: typing.Optional[dict[str, typing.Any]] = None
    related_detail_token: typing.Optional[str] = None
    source_account_type: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountAndDocumentAssetType(str, enum.Enum):
    TERMS_SCHEDULE = "TERMS_SCHEDULE"
    ACCOUNT_STATEMENT = "ACCOUNT_STATEMENT"
    SUMMARY_OF_CREDIT_TERMS = "SUMMARY_OF_CREDIT_TERMS"
    REWARDS_DISCLOSURE = "REWARDS_DISCLOSURE"
    PRIVACY_POLICY = "PRIVACY_POLICY"
    E_DISCLOSURE = "E_DISCLOSURE"
    BENEFITS_DISCLOSURE = "BENEFITS_DISCLOSURE"
    CARD_MEMBER_AGREEMENT = "CARD_MEMBER_AGREEMENT"


class AccountAprType(str, enum.Enum):
    GO_TO = "GO_TO"
    PROMOTIONAL = "PROMOTIONAL"


class AccountBillingCycleResponse(pydantic.BaseModel):
    account_token: str
    created_time: str
    current_end_time: str
    current_payment_due_date: str
    current_start_time: str
    next_end_time: str
    next_payment_due_date: str
    next_start_time: str
    short_code: str
    updated_time: str


class AccountBundleTransitionReq(pydantic.BaseModel):
    new_bundle_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AccountBundleTransitionResponse(pydantic.BaseModel):
    account_token: str
    new_bundle_token: str
    original_bundle_token: str
    token: str
    transition_state: str
    updated_time: str


class AccountBundleTransitionsPage(pydantic.BaseModel):
    count: int
    data: list["AccountBundleTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AccountCardsPage(pydantic.BaseModel):
    count: int
    data: list["CardResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AccountConfigMinPayment(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    min_payment_flat_amount: typing.Optional[float] = None
    min_payment_percentage: typing.Optional[float] = None
    override_end_time: typing.Optional[str] = None
    override_start_time: typing.Optional[str] = None


class AccountConfigPaymentHolds(pydantic.BaseModel):
    ach_hold_days: typing.Optional[int] = None
    check_hold_days: typing.Optional[int] = None


class AccountConfigResponse(pydantic.BaseModel):
    billing_cycle_day: int
    card_level: str
    e_disclosure_active: bool
    fees: typing.Optional[list["ConfigFeeScheduleResponse"]] = None
    min_payment: typing.Optional["AccountConfigMinPayment"] = None
    payment_due_day: typing.Optional[int] = None
    payment_due_interval: typing.Optional[int] = None
    payment_holds: "AccountConfigPaymentHolds"
    rewards: typing.Optional[list["AccountReward"]] = None


class AccountConfigUpdateReq(pydantic.BaseModel):
    e_disclosure_active: typing.Optional[bool] = None
    fees: typing.Optional[list['ConfigFeeScheduleReq']] = None
    min_payment: typing.Optional['AccountConfigMinPayment'] = None
    payment_due_interval: typing.Optional[int] = None
    payment_holds: typing.Optional['AccountConfigPaymentHolds'] = None


class AccountCreditBalanceRefundReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    method: typing.Optional['RefundMethod'] = None
    token: typing.Optional[str] = None


class AccountCreditBalanceRefundResponse(pydantic.BaseModel):
    account_token: str
    amount: float
    created_time: str
    description: str
    method: "RefundMethod"
    status: "PaymentStatus"
    token: str
    updated_time: str


class AccountDocumentResponse(pydantic.BaseModel):
    accepted_at: str
    asset_token: str
    asset_urls: "PolicyDocumentAssetURLs"
    effective_from: str


class AccountDocumentsPage(pydantic.BaseModel):
    count: int
    data: list["AccountDocumentResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AccountDocumentsResponse(pydantic.BaseModel):
    account_statement: "AccountDocumentResponse"
    benefits_disclosure: "AccountDocumentResponse"
    card_member_agreement: "AccountDocumentResponse"
    e_disclosure: "AccountDocumentResponse"
    privacy_policy: "AccountDocumentResponse"
    rewards_disclosure: "AccountDocumentResponse"
    summary_of_credit_terms: "AccountDocumentResponse"
    terms_schedule: "AccountDocumentResponse"


class AccountFee(pydantic.BaseModel):
    method: "Method"
    type_: "FeeType" = pydantic.Field(alias="type")
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountFeePage(pydantic.BaseModel):
    count: int
    data: list["AccountFeeResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AccountFeeReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    subtype: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountFeeResponse(pydantic.BaseModel):
    account_token: str
    amount: float
    applied_to_amount: typing.Optional[float] = None
    channel: str
    created_time: typing.Optional[str] = None
    currency_code: "CurrencyCode"
    description: str
    journal_tokens: list[str]
    method: str
    status: str
    subtype: str
    token: str
    type_: str = pydantic.Field(alias="type")
    value: float

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountHolderGroupListResponse(pydantic.BaseModel):
    count: int
    data: list["AccountHolderGroupResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AccountProductFeeType(str, enum.Enum):
    LATE_PAYMENT_FEE = "LATE_PAYMENT_FEE"
    RETURNED_PAYMENT_FEE = "RETURNED_PAYMENT_FEE"
    MONTHLY_FEE = "MONTHLY_FEE"
    ANNUAL_FEE = "ANNUAL_FEE"
    FOREIGN_TRANSACTION_FEE = "FOREIGN_TRANSACTION_FEE"


class AccountResponse(pydantic.BaseModel):
    activation_time: typing.Optional[str] = None
    apr_upper_limit: typing.Optional[float] = None
    available_credit: typing.Optional[float] = None
    bundle_token: typing.Optional[str] = None
    business_substatuses: typing.Optional[list[str]] = None
    business_token: typing.Optional[str] = None
    config: "AccountConfigResponse"
    created_time: str
    credit_limit: typing.Optional[float] = None
    credit_product_token: typing.Optional[str] = None
    currency_code: "CurrencyCode"
    current_balance: typing.Optional[float] = None
    description: typing.Optional[str] = None
    external_offer_id: typing.Optional[str] = None
    latest_statement_cycle_type: typing.Optional["CycleType"] = None
    max_apr_schedules: typing.Optional[list["MaxAPRSchedulesResponse"]] = None
    name: typing.Optional[str] = None
    remaining_min_payment_due: typing.Optional[float] = None
    remaining_statement_balance: typing.Optional[float] = None
    secured_account_token: typing.Optional[str] = None
    status: "AccountStatusEnum"
    substatuses: typing.Optional[list[str]] = None
    token: str
    type_: "AccountType" = pydantic.Field(alias="type")
    updated_time: str
    usages: typing.Optional[list["AccountUsageResponse"]] = None
    user_substatuses: typing.Optional[list[str]] = None
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountReward(pydantic.BaseModel):
    method: "Method"
    type_: "RewardType" = pydantic.Field(alias="type")
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountSignupBonusProgressResponse(pydantic.BaseModel):
    accrual_start_time: str
    maturity_time: str
    retrieval_time: typing.Optional[str] = None
    target_spend: float
    total_spend: float


class AccountStatusEnum(str, enum.Enum):
    UNACTIVATED = "UNACTIVATED"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"
    TERMINATED = "TERMINATED"
    CHARGE_OFF = "CHARGE_OFF"


class AccountTransactionPageResponse(pydantic.BaseModel):
    count: int
    data: list["AccountTransactionResponse"]
    is_more: bool
    start_index: int


class AccountTransactionResponse(pydantic.BaseModel):
    account_token: str
    amount: float
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    impact_time: typing.Optional[str] = None
    merchant: typing.Optional[dict[str, typing.Any]] = None
    status: str
    token: str
    type_: str = pydantic.Field(alias="type")
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountTransitionReq(pydantic.BaseModel):
    status: typing.Optional['AccountStatusEnum'] = None
    token: typing.Optional[str] = None


class AccountTransitionResponse(pydantic.BaseModel):
    account_token: str
    created_time: str
    original_status: "AccountStatusEnum"
    status: "AccountStatusEnum"
    token: str


class AccountTransitionsPage(pydantic.BaseModel):
    count: int
    data: list["AccountTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AccountType(str, enum.Enum):
    CONSUMER = "CONSUMER"
    BUSINESS = "BUSINESS"


class AccountUpdateReq(pydantic.BaseModel):
    apr_upper_limit: typing.Optional[float] = None
    config: typing.Optional['AccountConfigUpdateReq'] = None
    credit_limit: typing.Optional[dict[str, typing.Any]] = None
    latest_statement_cycle_type: typing.Optional['CycleType'] = None
    usages: typing.Optional[list['AccountUsageUpdateReq']] = None
    user_token: typing.Optional[str] = None


class AccountUsageResponse(pydantic.BaseModel):
    aprs: list["AprScheduleResponse"]
    fees: typing.Optional[list["AccountFee"]] = None
    type_: "BalanceType" = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountUsageUpdateReq(pydantic.BaseModel):
    aprs: typing.Optional[list["AprScheduleUpdateReq"]] = None
    type_: typing.Optional['BalanceType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountUserResponse(pydantic.BaseModel):
    address1: str
    address2: str
    city: str
    country: str
    credit_accounts: list[dict[str, typing.Any]]
    email: str
    first_name: str
    last_name: str
    phone: str
    state: str
    token: str
    zip: str


class AccountsPage(pydantic.BaseModel):
    count: int
    data: list["AccountResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AddressRequestModel(pydantic.BaseModel):
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class AddressResponseModel(pydantic.BaseModel):
    address1: str
    address2: str
    city: str
    country: str
    postal_code: str
    state: str
    zip: str


class AndroidPushTokenRequestAddress(pydantic.BaseModel):
    address1: str
    address2: str
    city: str
    country: str
    name: str
    phone: str
    postal_code: str
    state: str
    zip: str


class Application(pydantic.BaseModel):
    access_code: str
    assets_url: str
    client_api_base_url: str
    environment: str
    program: str
    program_short_code: str
    token: str


class AprScheduleEntryResponse(pydantic.BaseModel):
    apply_next_cycle: typing.Optional[bool] = None
    effective_date: typing.Optional[str] = None
    margin: typing.Optional[float] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")
    value: float

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AprScheduleEntryUpdateReq(pydantic.BaseModel):
    apply_next_cycle: typing.Optional[bool] = None
    effective_date: typing.Optional[str] = None
    margin: typing.Optional[float] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AprScheduleResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_date: typing.Optional[str] = None
    schedule: list["AprScheduleEntryResponse"]
    type_: "AccountAprType" = pydantic.Field(alias="type")
    updated_date: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AprScheduleUpdateReq(pydantic.BaseModel):
    schedule: typing.Optional[list['AprScheduleEntryUpdateReq']] = None
    type_: typing.Optional['AccountAprType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class Association(pydantic.BaseModel):
    card_group_token: str


class AuthControlExemptMidsListResponse(pydantic.BaseModel):
    count: int
    data: list["AuthControlExemptMidsResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AuthControlListResponse(pydantic.BaseModel):
    count: int
    data: list["AuthControlResponse"]
    end_index: int
    is_more: bool
    start_index: int


class AuthControls(pydantic.BaseModel):
    hold_expiration_days: typing.Optional[int] = None
    hold_increase: typing.Optional['HoldIncrease'] = None


class Authentication(pydantic.BaseModel):
    email_verified: bool
    email_verified_time: str
    last_password_update_channel: str
    last_password_update_time: str


class AutoReloadListResponse(pydantic.BaseModel):
    count: int
    data: list["AutoReloadResponseModel"]
    end_index: int
    is_more: bool
    start_index: int


class BadRequestError(pydantic.BaseModel):
    error_code: str
    error_message: str


class BalanceType(str, enum.Enum):
    PURCHASE = "PURCHASE"


class BankTransferListResponse(pydantic.BaseModel):
    count: int
    data: list["BankTransferResponseModel"]
    end_index: int
    is_more: bool
    start_index: int


class BankTransferTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["BankTransferTransitionResponseModel"]
    end_index: int
    is_more: bool
    start_index: int


class BillPayResponse(pydantic.BaseModel):
    amount: str
    biller_token: str
    created_time: str
    delivery_date: str
    last_modified_time: str
    payment_token: str
    payment_type: str
    processing_date: str
    status: str
    user_token: str


class BillingAddress(pydantic.BaseModel):
    address: typing.Optional[str] = None
    compressed_zip: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class BinPoolCreateRequest(pydantic.BaseModel):
    bin_prefixes: typing.Optional[list[str]] = None
    config: typing.Optional[str] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    pool_type: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_type: typing.Optional[str] = None


class BinPoolUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional[str] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    usage_type: typing.Optional[str] = None


class BinPrefixRequest(pydantic.BaseModel):
    bin_prefix: typing.Optional[str] = None
    status: typing.Optional[str] = None


class BulkCardOrderListResponse(pydantic.BaseModel):
    count: int
    data: list["BulkIssuanceResponse"]
    end_index: int
    is_more: bool
    start_index: int


class BundleCreateReq(pydantic.BaseModel):
    apr_policy_token: typing.Optional[str] = None
    credit_product_policy_token: typing.Optional[str] = None
    description: typing.Optional[str] = None
    document_policy_token: typing.Optional[str] = None
    fee_policy_token: typing.Optional[str] = None
    name: typing.Optional[str] = None
    offer_policy_token: typing.Optional[str] = None
    reward_policy_token: typing.Optional[str] = None
    status: typing.Optional['BundleResourceStatus'] = None
    token: typing.Optional[str] = None


class BundleResourceStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    SENT_FOR_REVISION = "SENT_FOR_REVISION"
    ACTIVE = "ACTIVE"
    REJECTED = "REJECTED"
    ARCHIVED = "ARCHIVED"
    APPROVED = "APPROVED"


class BundleResponse(pydantic.BaseModel):
    apr_policy_detail: "PolicyAprResponse"
    apr_policy_token: str
    created_time: str
    credit_product_policy_detail: "PolicyProductResponse"
    credit_product_policy_token: str
    description: str
    document_policy_detail: "PolicyDocumentResponse"
    document_policy_token: str
    fee_policy_detail: "PolicyFeeResponse"
    fee_policy_token: str
    name: str
    offer_policy_detail: "PolicyOfferResponse"
    offer_policy_token: str
    reward_policy_detail: "PolicyRewardResponse"
    reward_policy_token: str
    status: "BundleResourceStatus"
    token: str
    updated_time: str


class BundleResponsePage(pydantic.BaseModel):
    count: int
    data: list["BundleResponse"]
    end_index: int
    is_more: bool
    start_index: int


class BundleTransitionReq(pydantic.BaseModel):
    status: typing.Optional['BundleResourceStatus'] = None


class BundleTransitionResponse(pydantic.BaseModel):
    bundle_token: str
    created_time: str
    original_status: "BundleResourceStatus"
    status: "BundleResourceStatus"
    token: str


class BundleUpdateReq(pydantic.BaseModel):
    apr_policy_token: typing.Optional[str] = None
    credit_product_policy_token: typing.Optional[str] = None
    description: typing.Optional[str] = None
    document_policy_token: typing.Optional[str] = None
    fee_policy_token: typing.Optional[str] = None
    name: typing.Optional[str] = None
    offer_policy_token: typing.Optional[str] = None
    reward_policy_token: typing.Optional[str] = None


class BusinessCardHolderListResponse(pydantic.BaseModel):
    count: int
    data: list["BusinessCardHolderResponse"]
    end_index: int
    is_more: bool
    start_index: int


class BusinessTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["BusinessTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class BusinessTransitionRequest(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    idempotent_hash: typing.Optional[str] = pydantic.Field(
        default=None, alias="idempotentHash"
    )
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class BusinessTransitionResponse(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    channel: str
    created_time: typing.Optional[str] = None
    created_timestamp: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    reason: typing.Optional[str] = None
    reason_code: str
    status: str
    token: str


class BusinessUserCardHolderListResponse(pydantic.BaseModel):
    count: int
    data: list["UserCardHolderResponse"]
    end_index: int
    is_more: bool
    start_index: int


class CalculatedBalanceResponse(pydantic.BaseModel):
    available_credit: float
    current_balance: float


class CardFulfillmentRequest(pydantic.BaseModel):
    card_fulfillment_reason: typing.Optional[str] = None
    card_personalization: typing.Optional['CardPersonalization'] = None
    shipping: typing.Optional["Shipping"] = None


class CardFulfillmentResponse(pydantic.BaseModel):
    card_fulfillment_reason: typing.Optional[str] = None
    card_personalization: "CardPersonalization"
    shipping: typing.Optional["ShippingInformationResponse"] = None


class CardGroup(pydantic.BaseModel):
    card_tokens: typing.Optional[list[str]] = None
    created_time: typing.Optional[str] = None
    last_issued_card_token: typing.Optional[str] = None
    source_card_token: str
    token: str
    updated_time: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class CardGroupPage(pydantic.BaseModel):
    count: int
    data: list["CardGroup"]
    end_index: int
    is_more: bool
    start_index: int


class CardGroupReq(pydantic.BaseModel):
    card_token: typing.Optional[str] = None


class CardHolderNoteListResponse(pydantic.BaseModel):
    count: int
    data: list["CardholderNoteResponseModel"]
    end_index: int
    is_more: bool
    start_index: int


class CardListResponse(pydantic.BaseModel):
    count: int
    data: list["CardResponse"]
    end_index: int
    is_more: bool
    start_index: int


class CardProductListResponse(pydantic.BaseModel):
    count: int
    data: list["CardProductResponse"]
    end_index: int
    is_more: bool
    start_index: int


class CardResponse(pydantic.BaseModel):
    account_token: str
    created_time: str
    token: str
    updated_time: str
    user_token: str


class CardTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["CardTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class CardholderAddressListResponse(pydantic.BaseModel):
    count: int
    data: list["CardholderAddressResponse"]
    end_index: int
    is_more: bool
    start_index: int


class CardholderAddressResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address_1: str
    address_2: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    city: str
    country: str
    created_time: str
    first_name: str
    is_default_address: typing.Optional[bool] = None
    last_modified_time: str
    last_name: str
    phone: typing.Optional[str] = None
    postal_code: str
    state: str
    token: str
    user_token: typing.Optional[str] = None
    zip: str


class CashloadsResponseModel(pydantic.BaseModel):
    vendor_product_id: str


class ChargebackListResponse(pydantic.BaseModel):
    count: int
    data: list["ChargebackResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ChargebackTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["ChargebackTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ChargebackUpdateRequest(pydantic.BaseModel):
    reason_code: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    status: typing.Optional[str] = None


class ClearingModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    card_acceptor: typing.Optional["CardAcceptorModel"] = None
    force_post: typing.Optional[bool] = None
    is_refund: typing.Optional[bool] = None
    mid: typing.Optional[str] = None
    network_fees: typing.Optional[list["NetworkFeeModel"]] = None
    original_transaction_token: typing.Optional[str] = None
    vcn_data: typing.Optional["VcnDataModel"] = None
    webhook: typing.Optional["Webhook"] = None


class CommandoModeListResponse(pydantic.BaseModel):
    count: int
    data: list["CommandoModeResponse"]
    end_index: int
    is_more: bool
    start_index: int


class CommandoModeTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["CommandoModeTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ConfigFeeScheduleEntry(pydantic.BaseModel):
    effective_date: typing.Optional[str] = None
    method: typing.Optional['FeeMethod'] = None
    value: typing.Optional[float] = None


class ConfigFeeScheduleReq(pydantic.BaseModel):
    schedule: typing.Optional[list['ConfigFeeScheduleEntry']] = None
    type_: typing.Optional['AccountProductFeeType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ConfigFeeScheduleResponse(pydantic.BaseModel):
    active: bool
    created_date: str
    schedule: list["ConfigFeeScheduleEntry"]
    type_: "AccountProductFeeType" = pydantic.Field(alias="type")
    updated_date: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CurrencyBalance(pydantic.BaseModel):
    available_balance: float
    cached_balance: float
    credit_balance: float
    impacted_amount: float
    ledger_balance: float
    pending_credits: float


class CurrencyCode(str, enum.Enum):
    USD = "USD"


class CustomerDueDiligenceRequest(pydantic.BaseModel):
    answer: typing.Optional[str] = None
    question: typing.Optional[str] = None
    token: typing.Optional[str] = None


class CustomerDueDiligenceUpdateRequest(pydantic.BaseModel):
    answer: typing.Optional[str] = None


class CycleType(str, enum.Enum):
    BEGINNING_REVOLVING = "BEGINNING_REVOLVING"
    REVOLVING = "REVOLVING"
    END_REVOLVING = "END_REVOLVING"
    TRANSACTING = "TRANSACTING"


class DDARequest(pydantic.BaseModel):
    dda: typing.Optional[str] = None


class DelinquencyBucketResponse(pydantic.BaseModel):
    bucket_number: int
    current_due: float
    days_past_due: int
    past_due_carried_forward: float
    payment_due_date: str
    total_due: float


class DelinquencyStateResponse(pydantic.BaseModel):
    account_token: str
    buckets: typing.Optional[list["DelinquencyBucketResponse"]] = None
    current_due: float
    date_account_current: typing.Optional[str] = None
    date_account_delinquent: typing.Optional[str] = None
    delinquent_days_past_statement_end_date: typing.Optional[int] = None
    is_delinquent: bool
    total_days_past_due: int
    total_due: float
    total_past_due: float


class DelinquencyStatus(str, enum.Enum):
    CURRENT = "CURRENT"
    DELINQUENT = "DELINQUENT"


class DelinquencyTransitionResponse(pydantic.BaseModel):
    account_token: str
    bucket_count: typing.Optional[float] = None
    created_time: str
    current_due: typing.Optional[float] = None
    impact_time: str
    is_rolled_back: bool
    oldest_payment_due_date: typing.Optional[str] = None
    original_status: "DelinquencyStatus"
    status: "DelinquencyStatus"
    token: str
    total_due: typing.Optional[float] = None
    total_past_due: typing.Optional[float] = None
    transition_trigger_reason: "DelinquencyTransitionTriggerReason"
    transition_trigger_time: str
    updated_time: typing.Optional[str] = None


class DelinquencyTransitionTriggerReason(str, enum.Enum):
    PAYMENT = "PAYMENT"
    PAYMENT_VOID = "PAYMENT_VOID"
    CREDIT = "CREDIT"
    MINIMUM_PAYMENT_OVERRIDE = "MINIMUM_PAYMENT_OVERRIDE"
    STATEMENT_GENERATION = "STATEMENT_GENERATION"
    STATEMENT_AMENDMENT = "STATEMENT_AMENDMENT"
    REAGE = "REAGE"
    PAST_MIN_PAYMENT_DUE = "PAST_MIN_PAYMENT_DUE"


class DelinquencyTransitionsResponsePage(pydantic.BaseModel):
    count: int
    data: list["DelinquencyTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class DepositAccountResponse(pydantic.BaseModel):
    account_number: str
    allow_immediate_credit: typing.Optional[bool] = None
    business_token: typing.Optional[str] = None
    routing_number: str
    token: str
    user_token: typing.Optional[str] = None


class DepositAccountUpdateRequest(pydantic.BaseModel):
    allow_immediate_credit: typing.Optional[bool] = None


class DepositDepositResponse(pydantic.BaseModel):
    amount: float
    business_token: str
    company_discretionary_data: str
    company_entry_description: str
    company_identification: str
    company_name: str
    created_time: str
    direct_deposit_account_token: str
    individual_identification_number: str
    individual_name: str
    last_modified_time: str
    settlement_date: str
    standard_entry_class_code: str
    state: str
    state_reason: str
    state_reason_code: str
    token: str
    type_: str = pydantic.Field(alias="type")
    user_token: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DigitalWalletTokenListResponse(pydantic.BaseModel):
    count: int
    data: list["DigitalWalletToken"]
    end_index: int
    is_more: bool
    start_index: int


class DigitalWalletTokenTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["DigitalWalletTokenTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class DigitalWalletTokenization(pydantic.BaseModel):
    card_art_id: typing.Optional[str] = None
    provisioning_controls: typing.Optional['ProvisioningControls'] = None


class DirectDepositAccountListResponse(pydantic.BaseModel):
    count: int
    data: list["DirectDepositAccountResponse"]
    end_index: int
    is_more: bool
    start_index: int


class DirectDepositAccountRequest(pydantic.BaseModel):
    allow_immediate_credit: typing.Optional[bool] = None
    business_token: typing.Optional[str] = None
    customer_due_diligence: typing.Optional[list['CustomerDueDiligenceRequest']] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DirectDepositAccountTransitionRequest(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None


class DirectDepositListResponse(pydantic.BaseModel):
    count: int
    data: list["DepositDepositResponse"]
    end_index: int
    is_more: bool
    start_index: int


class DirectDepositRequest(pydantic.BaseModel):
    account_number: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    company_discretionary_data: typing.Optional[str] = None
    company_entry_description: typing.Optional[str] = None
    company_identification: typing.Optional[str] = None
    company_name: typing.Optional[str] = None
    early_pay_eligible: typing.Optional[bool] = pydantic.Field(
        default=None, alias="earlyPayEligible"
    )
    individual_identification_number: typing.Optional[str] = None
    individual_name: typing.Optional[str] = None
    settlement_date: typing.Optional[str] = None
    standard_entry_class_code: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DirectDepositTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["DirectDepositTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class DirectDepositTransitionRequest(pydantic.BaseModel):
    channel: typing.Optional[str] = None
    direct_deposit_token: typing.Optional[str] = None
    idempotent_hash: typing.Optional[str] = pydantic.Field(
        default=None, alias="idempotentHash"
    )
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DirectDepositTransitionResponse(pydantic.BaseModel):
    channel: str
    created_time: str
    direct_deposit_account_token: str
    direct_deposit_token: str
    reason: str
    reason_code: str
    state: str
    token: str
    transaction_token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DisputeCategory(str, enum.Enum):
    FRAUD = "FRAUD"
    AUTH = "AUTH"
    PROCESSING_ERROR = "PROCESSING_ERROR"
    CONSUMER_DISPUTE = "CONSUMER_DISPUTE"


class DisputeCreateReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    category: typing.Optional['DisputeCategory'] = None
    ledger_entry_token: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    token: typing.Optional[str] = None


class DisputeModel(pydantic.BaseModel):
    case_management_identifier: str
    reason: str


class DisputeResponse(pydantic.BaseModel):
    account_token: str
    amount: float
    category: "DisputeCategory"
    created_time: str
    ledger_entry_token: str
    notes: typing.Optional[str] = None
    resolved_at: typing.Optional[str] = None
    status: "DisputeStatus"
    token: str
    updated_time: str


class DisputeResponsePage(pydantic.BaseModel):
    count: int
    data: list["DisputeResponse"]
    end_index: int
    is_more: bool
    start_index: int


class DisputeStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    REVERSED = "REVERSED"
    AH_WON = "AH_WON"
    AH_LOST = "AH_LOST"
    REFUNDED = "REFUNDED"


class DisputeTransitionReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    interest_adjustments: typing.Optional[list["MigrateDisputeInterestAdjustment"]] = (
        None
    )
    notes: typing.Optional[str] = None
    source_created_time: typing.Optional[str] = None
    status: typing.Optional['DisputeStatus'] = None
    token: typing.Optional[str] = None


class DisputeTransitionResponse(pydantic.BaseModel):
    account_token: str
    amount: float
    created_time: str
    notes: typing.Optional[str] = None
    status: "DisputeStatus"
    token: str


class Error(pydantic.BaseModel):
    code: int
    message: str


class ExpirationOffset(pydantic.BaseModel):
    min_offset: typing.Optional['MinOffset'] = None
    unit: typing.Optional[str] = None
    value: typing.Optional[int] = None


class FeeListResponse(pydantic.BaseModel):
    count: int
    data: list["FeeResponse"]
    end_index: int
    is_more: bool
    start_index: int


class FeeMethod(str, enum.Enum):
    FLAT = "FLAT"
    PERCENTAGE = "PERCENTAGE"


class FeeStatusEnum(str, enum.Enum):
    PENDING = "PENDING"
    POSTED = "POSTED"
    REVERSED = "REVERSED"


class FeeType(str, enum.Enum):
    FOREIGN_TRANSACTION_FEE = "FOREIGN_TRANSACTION_FEE"
    OVER_LIMIT_FEE = "OVER_LIMIT_FEE"
    LATE_PAYMENT_FEE = "LATE_PAYMENT_FEE"
    RETURNED_PAYMENT_FEE = "RETURNED_PAYMENT_FEE"
    CARD_REPLACEMENT_FEE = "CARD_REPLACEMENT_FEE"
    MINIMUM_INTEREST_FEE = "MINIMUM_INTEREST_FEE"
    MINIMUM_INTEREST_FEE_REVERSAL = "MINIMUM_INTEREST_FEE_REVERSAL"
    ANNUAL_FEE = "ANNUAL_FEE"
    MONTHLY_FEE = "MONTHLY_FEE"
    ACCOUNT_FEE = "ACCOUNT_FEE"


class FinalizeMigrationStatusResponse(pydantic.BaseModel):
    account_token: str
    available_credit_adjustment: float
    created_time: str
    current_balance_adjustment: float
    expected_available_credit: float
    expected_current_balance: float
    final_available_credit: float
    final_current_balance: float
    status: str
    token: str
    updated_time: str
    user_token: str


class ForbiddenError(pydantic.BaseModel):
    error_code: str
    error_message: str


class FraudFeedbackRequest(pydantic.BaseModel):
    actor: typing.Optional[str] = None
    amount: typing.Optional[str] = None
    is_fraud: typing.Optional[bool] = None
    status: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


class FraudFeedbackResponse(pydantic.BaseModel):
    message: str


class FulfillmentAddressResponse(pydantic.BaseModel):
    address1: str
    address2: str
    city: str
    country: str
    first_name: str
    last_name: str
    middle_name: str
    phone: str
    postal_code: str
    state: str
    zip: str


class FulfillmentRequest(pydantic.BaseModel):
    card_personalization: typing.Optional['CardPersonalization'] = None
    shipping: typing.Optional["Shipping"] = None


class FulfillmentResponse(pydantic.BaseModel):
    card_personalization: "CardPersonalization"
    shipping: typing.Optional["ShippingInformationResponse"] = None


class FundingAccountListResponse(pydantic.BaseModel):
    count: int
    data: list["FundingAccountResponseModel"]
    end_index: int
    is_more: bool
    start_index: int


class GPAUnloadListResponse(pydantic.BaseModel):
    count: int
    data: list["GpaReturns"]
    end_index: int
    is_more: bool
    start_index: int


class IdentificationRequestModel(pydantic.BaseModel):
    expiration_date: typing.Optional[str] = None
    issuing_country: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class IdentificationResponseModel(pydantic.BaseModel):
    expiration_date: str
    issuing_country: str
    type_: str = pydantic.Field(alias="type")
    value: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ImagesCarrier(pydantic.BaseModel):
    message_1: typing.Optional[str] = None
    name: typing.Optional[str] = None


class InterestCalculation(pydantic.BaseModel):
    day_count: typing.Optional[str] = None
    exclude_tran_types: typing.Optional[list[str]] = None
    grace_days_application: typing.Optional[str] = None
    interest_application: typing.Optional[list[str]] = None
    interest_on_grace_reactivation: typing.Optional['InterestOnGraceReactivationEnum'] = None
    method: typing.Optional[str] = None
    minimum_interest: typing.Optional[float] = None


class InterestOnGraceReactivationEnum(str, enum.Enum):
    ACCRUE_FULL_CYCLE = "ACCRUE_FULL_CYCLE"
    ACCRUE_PAYMENT_DATE = "ACCRUE_PAYMENT_DATE"
    WAIVE = "WAIVE"


class InternalServerError(pydantic.BaseModel):
    error_code: str
    error_message: str


class JournalEntriesPage(pydantic.BaseModel):
    count: int
    data: list["JournalEntry"]
    end_index: int
    is_more: bool
    start_index: int


class JournalEntry(pydantic.BaseModel):
    account_token: str
    amount: float
    card_token: typing.Optional[str] = None
    created_time: str
    currency_code: "CurrencyCode"
    detail_object: typing.Optional[dict[str, typing.Any]] = None
    detail_token: str
    group: str
    id: str
    impact_time: str
    memo: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    original_currency: typing.Optional["OriginalCurrency"] = None
    program_migration_time: typing.Optional[str] = None
    related_token: typing.Optional[str] = None
    request_time: str
    root_token: typing.Optional[str] = None
    status: str
    token: str
    type_: str = pydantic.Field(alias="type")
    user_token: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class KYCListResponse(pydantic.BaseModel):
    count: int
    data: list["KycResponse"]
    end_index: int
    is_more: bool
    start_index: int


class LedgerEntriesPage(pydantic.BaseModel):
    count: int
    data: list["LedgerEntry"]
    end_index: int
    is_more: bool
    start_index: int


class LedgerEntry(pydantic.BaseModel):
    account_token: str
    amount: float
    card_token: str
    created_time: str
    currency_code: "CurrencyCode"
    detail_object: typing.Optional[dict[str, typing.Any]] = None
    detail_token: str
    group: str
    id: str
    impact_time: str
    memo: str
    metadata: typing.Optional[dict[str, typing.Any]] = None
    original_currency: typing.Optional["OriginalCurrency"] = None
    related_token: typing.Optional[str] = None
    request_time: str
    root_token: typing.Optional[str] = None
    status: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class LinkedAccountBalanceResponse(pydantic.BaseModel):
    account_balance: float
    available_balance: float
    balance_iso_currency_code: str
    created_time: str
    last_modified_time: str
    processor_token: str


class MCCConfig(pydantic.BaseModel):
    authorization_controls: typing.Optional['AuthControls'] = None


class MCCGroupListResponse(pydantic.BaseModel):
    count: int
    data: list["MccGroupModel"]
    end_index: int
    is_more: bool
    start_index: int


class MaxAPRSchedulesResponse(pydantic.BaseModel):
    end_date: typing.Optional[str] = None
    reason: str
    start_date: str
    value: float


class MerchantGroupListResponse(pydantic.BaseModel):
    count: int
    data: list["MerchantGroupResponse"]
    end_index: int
    is_more: bool
    start_index: int


class MerchantScope(pydantic.BaseModel):
    attribute: typing.Optional[str] = None
    decline_other_merchants: typing.Optional[bool] = None
    scope: typing.Optional[str] = None


class Method(str, enum.Enum):
    PERCENTAGE = "PERCENTAGE"
    FLAT = "FLAT"


class MigrateDisputeInterestAdjustment(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None


class MigrationResponse(pydantic.BaseModel):
    success: bool


class MinOffset(pydantic.BaseModel):
    unit: str
    value: int


class OrderScope(pydantic.BaseModel):
    gpa: typing.Optional['Gpa'] = None
    msa: typing.Optional['Msa'] = None


class OriginalCurrency(pydantic.BaseModel):
    amount: float
    code: str


class PTCAddress(pydantic.BaseModel):
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    county: typing.Optional[str] = None
    line1: typing.Optional[str] = None
    line2: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None


class PTCPhone(pydantic.BaseModel):
    country_code: typing.Optional[str] = None
    number: typing.Optional[str] = None


class PTCSoftDescriptor(pydantic.BaseModel):
    address: typing.Optional['PTCAddress'] = None
    email: typing.Optional[str] = None
    name: typing.Optional[str] = None
    phone: typing.Optional["PTCPhone"] = None


class PaymentAllocationOrderEnum(str, enum.Enum):
    INTEREST = "INTEREST"
    FEES = "FEES"
    PRINCIPAL = "PRINCIPAL"


class PaymentAllocationResponse(pydantic.BaseModel):
    amount: float
    bucket: str


class PaymentCreateReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    hold_days: typing.Optional[int] = None
    impact_time: typing.Optional[str] = None
    metadata: typing.Optional[str] = None
    method: typing.Optional[str] = None
    payment_source_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class PaymentDetailResponse(pydantic.BaseModel):
    account_token: str
    allocations: typing.Optional[list["PaymentAllocationResponse"]] = None
    amount: float
    created_time: str
    currency_code: "CurrencyCode"
    description: str
    hold_days: int
    hold_end_time: typing.Optional[str] = None
    is_manually_released: typing.Optional[bool] = None
    metadata: typing.Optional[str] = None
    method: str
    on_hold: typing.Optional[bool] = None
    payment_schedule_token: typing.Optional[str] = None
    payment_source_token: typing.Optional[str] = None
    program_migration_time: typing.Optional[str] = None
    refund_details: typing.Optional["RefundDetailsResponse"] = None
    returned_details: typing.Optional["ReturnedDetails"] = None
    status: "PaymentStatus"
    token: str
    transitions: list["PaymentTransitionResponse"]
    updated_time: str
    waive_returned_payment_fee: typing.Optional[bool] = None


class PaymentReminderPage(pydantic.BaseModel):
    count: int
    data: list["PaymentReminderResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PaymentReminderResponse(pydantic.BaseModel):
    account_token: str
    created_time: str
    days_until_due: int
    payment_cutoff_date: str
    payment_due_date: str
    remaining_minimum_payment_due: float
    statement_summary_token: str
    token: str


class PaymentScheduleAmountCategory(str, enum.Enum):
    FIXED = "FIXED"
    MINIMUM_PAYMENT = "MINIMUM_PAYMENT"
    REMAINING_STATEMENT_BALANCE = "REMAINING_STATEMENT_BALANCE"
    CURRENT_BALANCE = "CURRENT_BALANCE"


class PaymentScheduleCreateReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    amount_category: typing.Optional['PaymentScheduleAmountCategory'] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    frequency: typing.Optional['PaymentScheduleFrequency'] = None
    next_payment_impact_date: typing.Optional[str] = None
    payment_day: typing.Optional[str] = None
    payment_source_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class PaymentScheduleFrequency(str, enum.Enum):
    ONCE = "ONCE"
    MONTHLY = "MONTHLY"


class PaymentSchedulePage(pydantic.BaseModel):
    count: int
    data: list["PaymentScheduleResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PaymentScheduleResponse(pydantic.BaseModel):
    account_token: str
    amount: typing.Optional[float] = None
    amount_category: "PaymentScheduleAmountCategory"
    created_time: typing.Optional[str] = None
    currency_code: "CurrencyCode"
    description: typing.Optional[str] = None
    frequency: "PaymentScheduleFrequency"
    next_payment_impact_date: typing.Optional[str] = None
    payment_day: typing.Optional[str] = None
    payment_source_token: typing.Optional[str] = None
    status: "PaymentScheduleStatus"
    token: str
    updated_time: typing.Optional[str] = None


class PaymentScheduleStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    TERMINATED = "TERMINATED"


class PaymentScheduleTransitionCreateReq(pydantic.BaseModel):
    status: typing.Optional['PaymentScheduleStatus'] = None
    token: typing.Optional[str] = None


class PaymentScheduleTransitionPage(pydantic.BaseModel):
    count: int
    data: list["PaymentScheduleTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PaymentScheduleTransitionResponse(pydantic.BaseModel):
    account_token: str
    created_time: str
    payment_schedule_token: str
    status: "PaymentScheduleStatus"
    token: str
    updated_time: str


class PaymentSourceCreateReq(pydantic.BaseModel):
    account_number: typing.Optional[str] = None
    account_token: typing.Optional[str] = None
    bank_name: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    name: typing.Optional[str] = None
    owner: typing.Optional[str] = None
    routing_number: typing.Optional[str] = None
    source_type: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    verification_notes: typing.Optional[str] = None
    verification_override: typing.Optional[bool] = None


class PaymentSourcePage(pydantic.BaseModel):
    count: int
    data: list["PaymentSourceResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PaymentSourceResponse(pydantic.BaseModel):
    account_suffix: str
    account_token: str
    bank_name: typing.Optional[str] = None
    business_token: str
    created_time: str
    last_modified_time: str
    metadata: dict[str, typing.Any]
    name: str
    owner: str
    routing_number: str
    source_type: str
    status: "PaymentSourceStatusEnum"
    token: str
    user_token: str
    verification_notes: str
    verification_status: str


class PaymentSourceStatusEnum(str, enum.Enum):
    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    INACTIVE = "INACTIVE"


class PaymentSourceUpdateReq(pydantic.BaseModel):
    status: typing.Optional['PaymentSourceStatusEnum'] = None


class PaymentStatus(str, enum.Enum):
    INITIATED = "INITIATED"
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    SUBMITTED = "SUBMITTED"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    RETURNED = "RETURNED"
    REFUNDED = "REFUNDED"
    SYS_ERROR = "SYS_ERROR"
    ACH_ERROR = "ACH_ERROR"


class PaymentTransitionReq(pydantic.BaseModel):
    refund_details: typing.Optional["RefundDetails"] = None
    status: typing.Optional['PaymentStatus'] = None
    token: typing.Optional[str] = None
    waive_returned_payment_fee: typing.Optional[bool] = None


class PaymentTransitionResponse(pydantic.BaseModel):
    account_token: str
    created_time: typing.Optional[str] = None
    payment_token: str
    status: "PaymentStatus"
    token: str


class PaymentsPage(pydantic.BaseModel):
    count: int
    data: list["PaymentDetailResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PeriodicFeeSchedule(pydantic.BaseModel):
    amount: float
    effective_date: str
    next_fee_impact_date: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class PeriodicFeeSchedulePage(pydantic.BaseModel):
    count: int
    data: list["PeriodicFeeSchedule"]
    end_index: int
    is_more: bool
    start_index: int


class PoliciesDocumentPage(pydantic.BaseModel):
    count: int
    data: list["PolicyDocumentResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PoliciesProductPage(pydantic.BaseModel):
    count: int
    data: list["PolicyProductResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PolicyAprCreateReq(pydantic.BaseModel):
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    purchases: typing.Optional['PolicyAprPurchaseReq'] = None
    token: typing.Optional[str] = None


class PolicyAprPurchaseReq(pydantic.BaseModel):
    external_token: typing.Optional[str] = None
    name: typing.Optional[str] = None
    tiers: typing.Optional[list['PolicyAprTierReq']] = None


class PolicyAprPurchaseResponse(pydantic.BaseModel):
    external_token: str
    name: str
    tiers: list["PolicyAprTierResponse"]


class PolicyAprResponse(pydantic.BaseModel):
    created_time: str
    description: str
    effective_date: str
    name: str
    purchases: "PolicyAprPurchaseResponse"
    token: str
    updated_time: str


class PolicyAprTierReq(pydantic.BaseModel):
    margin_rate: typing.Optional[float] = None


class PolicyAprTierResponse(pydantic.BaseModel):
    apr: float
    margin_rate: float


class PolicyAprUpdateReq(pydantic.BaseModel):
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    purchases: typing.Optional["PolicyAprPurchaseReq"] = None
    token: typing.Optional[str] = None


class PolicyAprsPage(pydantic.BaseModel):
    count: int
    data: list["PolicyAprResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PolicyDocumentAssetAndTemplateReq(pydantic.BaseModel):
    asset_token: typing.Optional[str] = None
    template_token: typing.Optional[str] = None


class PolicyDocumentAssetAndTemplateResponse(pydantic.BaseModel):
    asset_created_time: str
    asset_token: str
    asset_urls: "PolicyDocumentAssetURLs"
    template_created_time: str
    template_token: str
    template_urls: "PolicyDocumentTemplateURLs"


class PolicyDocumentAssetReq(pydantic.BaseModel):
    asset_token: typing.Optional[str] = None


class PolicyDocumentAssetResponse(pydantic.BaseModel):
    asset_created_time: str
    asset_token: str
    asset_urls: "PolicyDocumentAssetURLs"


class PolicyDocumentAssetURLs(pydantic.BaseModel):
    html: str
    pdf: str
    png: str


class PolicyDocumentCreateReq(pydantic.BaseModel):
    account_statement: typing.Optional['PolicyDocumentTemplateReq'] = None
    benefits_disclosure_premium: typing.Optional['PolicyDocumentAssetReq'] = None
    benefits_disclosure_traditional: typing.Optional['PolicyDocumentAssetReq'] = None
    card_member_agreement: typing.Optional['PolicyDocumentAssetReq'] = None
    e_disclosure: typing.Optional['PolicyDocumentAssetReq'] = None
    name: typing.Optional[str] = None
    noaa_multiple_reason_with_dodd_frank: typing.Optional['PolicyDocumentTemplateReq'] = None
    noaa_single_reason: typing.Optional['PolicyDocumentTemplateReq'] = None
    noaa_single_reason_with_dodd_frank: typing.Optional['PolicyDocumentTemplateReq'] = None
    pre_qualification_disclosure: typing.Optional[
        "PolicyDocumentAssetAndTemplateReq"
    ] = None
    privacy_policy: typing.Optional['PolicyDocumentAssetReq'] = None
    rewards_disclosure: typing.Optional["PolicyDocumentAssetAndTemplateReq"] = None
    summary_of_credit_terms: typing.Optional['PolicyDocumentAssetAndTemplateReq'] = None
    terms_schedule: typing.Optional['PolicyDocumentTemplateReq'] = None
    token: typing.Optional[str] = None


class PolicyDocumentResponse(pydantic.BaseModel):
    account_statement: "PolicyDocumentTemplateResponse"
    benefits_disclosure_premium: "PolicyDocumentAssetResponse"
    benefits_disclosure_traditional: "PolicyDocumentAssetResponse"
    card_member_agreement: "PolicyDocumentAssetResponse"
    created_time: str
    e_disclosure: "PolicyDocumentAssetResponse"
    name: str
    noaa_multiple_reason_with_dodd_frank: "PolicyDocumentTemplateResponse"
    noaa_single_reason: "PolicyDocumentTemplateResponse"
    noaa_single_reason_with_dodd_frank: "PolicyDocumentTemplateResponse"
    pre_qualification_disclosure: "PolicyDocumentAssetAndTemplateResponse"
    privacy_policy: "PolicyDocumentAssetResponse"
    rewards_disclosure: "PolicyDocumentAssetAndTemplateResponse"
    summary_of_credit_terms: "PolicyDocumentAssetAndTemplateResponse"
    terms_schedule: "PolicyDocumentTemplateResponse"
    token: str
    updated_time: str


class PolicyDocumentTemplateReq(pydantic.BaseModel):
    template_token: typing.Optional[str] = None


class PolicyDocumentTemplateResponse(pydantic.BaseModel):
    template_created_time: str
    template_token: str
    template_urls: "PolicyDocumentTemplateURLs"


class PolicyDocumentTemplateURLs(pydantic.BaseModel):
    html: str


class PolicyDocumentUpdateReq(pydantic.BaseModel):
    account_statement: typing.Optional['PolicyDocumentTemplateReq'] = None
    benefits_disclosure_premium: typing.Optional['PolicyDocumentAssetReq'] = None
    benefits_disclosure_traditional: typing.Optional['PolicyDocumentAssetReq'] = None
    card_member_agreement: typing.Optional['PolicyDocumentAssetReq'] = None
    e_disclosure: typing.Optional['PolicyDocumentAssetReq'] = None
    name: typing.Optional[str] = None
    noaa_multiple_reason_with_dodd_frank: typing.Optional['PolicyDocumentTemplateReq'] = None
    noaa_single_reason: typing.Optional['PolicyDocumentTemplateReq'] = None
    noaa_single_reason_with_dodd_frank: typing.Optional['PolicyDocumentTemplateReq'] = None
    pre_qualification_disclosure: typing.Optional[
        "PolicyDocumentAssetAndTemplateReq"
    ] = None
    privacy_policy: typing.Optional['PolicyDocumentAssetReq'] = None
    rewards_disclosure: typing.Optional["PolicyDocumentAssetAndTemplateReq"] = None
    summary_of_credit_terms: typing.Optional['PolicyDocumentAssetAndTemplateReq'] = None
    terms_schedule: typing.Optional['PolicyDocumentTemplateReq'] = None


class PolicyFeeAccount(pydantic.BaseModel):
    annual_fee: typing.Optional['PolicyFeePeriodic'] = None
    foreign_transaction_fee: typing.Optional['PolicyFeeForeignTransaction'] = None
    late_payment: typing.Optional['PolicyFeePayment'] = None
    monthly_fee: typing.Optional['PolicyFeePeriodic'] = None
    returned_payment: typing.Optional['PolicyFeePayment'] = None


class PolicyFeeCreateReq(pydantic.BaseModel):
    account: typing.Optional['PolicyFeeAccount'] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class PolicyFeeForeignTransaction(pydantic.BaseModel):
    default_method: typing.Optional[str] = None
    default_value: typing.Optional[float] = None


class PolicyFeePayment(pydantic.BaseModel):
    default_method: typing.Optional[str] = None
    default_value: typing.Optional[float] = None


class PolicyFeePeriodic(pydantic.BaseModel):
    exclude_from_interest_calc: typing.Optional[bool] = None
    fee_amount: typing.Optional[float] = None
    number_of_days_post_activation: typing.Optional[float] = None


class PolicyFeeResponse(pydantic.BaseModel):
    account: "PolicyFeeAccount"
    created_time: str
    description: str
    name: str
    token: str
    updated_time: str


class PolicyFeeUpdateReq(pydantic.BaseModel):
    account: typing.Optional["PolicyFeeAccount"] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    periodic: typing.Optional["PolicyFeePeriodic"] = None


class PolicyFeesPage(pydantic.BaseModel):
    count: int
    data: list["PolicyFeeResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PolicyOfferResponse(pydantic.BaseModel):
    created_time: str
    description: str
    name: str
    token: str
    updated_time: str


class PolicyProductAddCardProductReq(pydantic.BaseModel):
    card_product_token: typing.Optional[str] = None
    level: typing.Optional['PolicyProductCardProductLevel'] = None


class PolicyProductCardProductLevel(str, enum.Enum):
    PREMIUM = "PREMIUM"
    TRADITIONAL = "TRADITIONAL"


class PolicyProductCardProductReq(pydantic.BaseModel):
    level: typing.Optional['PolicyProductCardProductLevel'] = None
    token: typing.Optional[str] = None


class PolicyProductCardProductResponse(pydantic.BaseModel):
    level: "PolicyProductCardProductLevel"
    network: str
    token: str


class PolicyProductCreateReq(pydantic.BaseModel):
    card_products: typing.Optional[list['PolicyProductCardProductReq']] = None
    classification: typing.Optional['ProductClassification'] = None
    credit_line: typing.Optional['ProductCreditLine'] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    interest_calculation: typing.Optional['InterestCalculation'] = None
    name: typing.Optional[str] = None
    payments: typing.Optional['PolicyProductPaymentConfiguration'] = None
    product_sub_type: typing.Optional['ProductSubType'] = None
    product_type: typing.Optional['ProductType'] = None
    token: typing.Optional[str] = None
    usage: typing.Optional[list['BalanceType']] = None


class PolicyProductMinPaymentCalculation(pydantic.BaseModel):
    include_overlimit_amount: typing.Optional[bool] = None
    include_past_due_amount: typing.Optional[bool] = None
    min_payment_flat_amount: typing.Optional[float] = None
    min_payment_percentage: typing.Optional["PolicyProductMinPaymentPercentage"] = None


class PolicyProductMinPaymentPercentage(pydantic.BaseModel):
    include_all_fees_charged: typing.Optional[bool] = None
    include_interest_charged: typing.Optional[bool] = None
    percentage_of_balance: typing.Optional[float] = None


class PolicyProductPaymentConfiguration(pydantic.BaseModel):
    allocation_order: typing.Optional[list['PaymentAllocationOrderEnum']] = None
    billing_cycle_day: typing.Optional[int] = None
    billing_cycle_day_strategy: typing.Optional[str] = None
    billing_cycle_frequency: typing.Optional[str] = None
    due_day: typing.Optional[int] = None
    min_payment_calculation: typing.Optional['PolicyProductMinPaymentCalculation'] = None
    payment_due_interval: typing.Optional[int] = None


class PolicyProductResponse(pydantic.BaseModel):
    card_products: list["PolicyProductCardProductResponse"]
    classification: "ProductClassification"
    created_time: str
    credit_line: "ProductCreditLine"
    currency_code: "CurrencyCode"
    description: str
    interest_calculation: "InterestCalculation"
    name: str
    payments: "PolicyProductPaymentConfiguration"
    product_sub_type: "ProductSubType"
    product_type: "ProductType"
    token: str
    updated_time: str
    usage: list["BalanceType"]


class PolicyProductUpdateReq(pydantic.BaseModel):
    card_products: typing.Optional[list['PolicyProductCardProductReq']] = None
    classification: typing.Optional['ProductClassification'] = None
    credit_line: typing.Optional['ProductCreditLine'] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    interest_calculation: typing.Optional['InterestCalculation'] = None
    name: typing.Optional[str] = None
    payments: typing.Optional['PolicyProductPaymentConfiguration'] = None
    product_sub_type: typing.Optional['ProductSubType'] = None
    product_type: typing.Optional['ProductType'] = None
    usage: typing.Optional[list['BalanceType']] = None


class PolicyRewardAccrualType(str, enum.Enum):
    DEFAULT = "DEFAULT"
    PAYMENT = "PAYMENT"


class PolicyRewardConversion(pydantic.BaseModel):
    conversion_increment: typing.Optional[int] = None
    conversion_rate: typing.Optional[decimal.Decimal] = None
    currency: typing.Optional[str] = None
    type_: typing.Optional['PolicyRewardConversionType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class PolicyRewardConversionType(str, enum.Enum):
    STATEMENT_CREDIT = "STATEMENT_CREDIT"


class PolicyRewardExclusions(pydantic.BaseModel):
    custom_exclusions: typing.Optional[list[str]] = None
    use_default_exclusions: typing.Optional[bool] = None


class PolicyRewardPage(pydantic.BaseModel):
    count: int
    data: list["PolicyRewardResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PolicyRewardPlatformRule(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    attributes: typing.Optional["PolicyRewardRuleAttributes"] = None
    calculation_type: typing.Optional[str] = None
    description: typing.Optional[str] = None
    multiplier: typing.Optional[float] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class PolicyRewardRedemptionStrategy(str, enum.Enum):
    AUTO = "AUTO"
    MANUAL = "MANUAL"


class PolicyRewardReq(pydantic.BaseModel):
    accrual_strategy: typing.Optional["PolicyRewardAccrualType"] = None
    conversions: typing.Optional[list['PolicyRewardConversion']] = None
    description: typing.Optional[str] = None
    exclusions: typing.Optional['PolicyRewardExclusions'] = None
    name: typing.Optional[str] = None
    redemption_strategy: typing.Optional["PolicyRewardRedemptionStrategy"] = None
    rounding_strategy: typing.Optional["PolicyRewardRoundingStrategy"] = None
    rules: typing.Optional[list['PolicyRewardPlatformRule']] = None
    settlement_strategy: typing.Optional['PolicyRewardSettlementType'] = None
    token: typing.Optional[str] = None


class PolicyRewardResponse(pydantic.BaseModel):
    accrual_strategy: "PolicyRewardAccrualType"
    conversions: list["PolicyRewardConversion"]
    created_time: str
    description: str
    exclusions: "PolicyRewardExclusions"
    name: str
    redemption_strategy: "PolicyRewardRedemptionStrategy"
    rounding_strategy: "PolicyRewardRoundingStrategy"
    rules: list["PolicyRewardPlatformRule"]
    settlement_strategy: "PolicyRewardSettlementType"
    token: str
    updated_time: str


class PolicyRewardRoundingStrategy(str, enum.Enum):
    ROUND_UP = "ROUND_UP"
    ROUND_DOWN = "ROUND_DOWN"
    ROUND_HALF_EVEN = "ROUND_HALF_EVEN"
    ROUND_HALF_EVEN_WHOLE = "ROUND_HALF_EVEN_WHOLE"


class PolicyRewardRuleAttributes(pydantic.BaseModel):
    max_spend: typing.Optional[float] = None
    mcc: typing.Optional[list[str]] = None
    mid: typing.Optional[list[str]] = None
    min_spend: typing.Optional[float] = None
    spend_days: typing.Optional[int] = None
    spend_total: typing.Optional[float] = None


class PolicyRewardSettlementType(str, enum.Enum):
    STATEMENT = "STATEMENT"
    LIVE = "LIVE"


class PolicyType(str, enum.Enum):
    APR = "APR"
    DOCUMENT = "DOCUMENT"
    FEE = "FEE"
    OFFER = "OFFER"
    PRODUCT = "PRODUCT"
    REWARD = "REWARD"
    ALL = "ALL"


class PostTokenizationAuthenticationDecisionRequest(pydantic.BaseModel):
    auth_request_correlation_id: typing.Optional[str] = pydantic.Field(
        default=None, alias="authRequestCorrelationId"
    )
    authentication_method: typing.Optional[str] = pydantic.Field(default=None, alias='authenticationMethod')
    comment_text: typing.Optional[str] = pydantic.Field(
        default=None, alias="commentText"
    )
    decision: typing.Optional[str] = None
    token_unique_reference: typing.Optional[str] = pydantic.Field(default=None, alias='tokenUniqueReference')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class PostTokenizationAuthenticationDecisionResponse(pydantic.BaseModel):
    message: str
    status: str


class PrimaryContactInfoModel(pydantic.BaseModel):
    department: typing.Optional[str] = None
    email: typing.Optional[str] = None
    extension: typing.Optional[str] = None
    fax: typing.Optional[str] = None
    full_name: typing.Optional[str] = None
    mobile: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    title: typing.Optional[str] = None


class ProductClassification(str, enum.Enum):
    CONSUMER = "CONSUMER"
    SMALL_AND_MEDIUM_BUSINESS = "SMALL_AND_MEDIUM_BUSINESS"


class ProductConfig(pydantic.BaseModel):
    billing_cycle_day: typing.Optional[int] = None
    billing_cycle_day_strategy: typing.Optional[str] = None
    billing_cycle_frequency: typing.Optional[str] = None
    fees: typing.Optional[list["ProductFeeType"]] = None
    payment_due_day: typing.Optional[int] = None
    payment_due_interval: typing.Optional[int] = None
    periodic_fees: typing.Optional[list[dict[str, typing.Any]]] = None


class ProductCreateReq(pydantic.BaseModel):
    card_product_tokens: typing.Optional[list[str]] = None
    classification: typing.Optional['ProductClassification'] = None
    config: typing.Optional['ProductConfig'] = None
    credit_line: typing.Optional['ProductCreditLine'] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    interest_calculation: typing.Optional['InterestCalculation'] = None
    min_payment_calculation: typing.Optional["ProductMinPaymentCalculation"] = None
    min_payment_flat_amount: typing.Optional[float] = None
    min_payment_percentage: typing.Optional[float] = None
    name: typing.Optional[str] = None
    payment_allocation_order: typing.Optional[list['PaymentAllocationOrderEnum']] = None
    product_sub_type: typing.Optional['ProductSubType'] = None
    product_type: typing.Optional['ProductType'] = None
    status: typing.Optional["ResourceStatus"] = None
    token: typing.Optional[str] = None
    usage: typing.Optional[list['BalanceType']] = None


class ProductCreditLine(pydantic.BaseModel):
    max: typing.Optional[float] = None
    min: typing.Optional[float] = None


class ProductFeeType(str, enum.Enum):
    LATE_PAYMENT_FEE = "LATE_PAYMENT_FEE"
    RETURNED_PAYMENT_FEE = "RETURNED_PAYMENT_FEE"
    FOREIGN_TRANSACTION_FEE = "FOREIGN_TRANSACTION_FEE"


class ProductMinPaymentCalcFeeType(pydantic.BaseModel):
    pass


class ProductMinPaymentCalculation(pydantic.BaseModel):
    include_past_due_amount: typing.Optional[bool] = None
    min_payment_flat_amount: typing.Optional[float] = None
    min_payment_percentage: typing.Optional['ProductMinPaymentPercentage'] = None


class ProductMinPaymentPercentage(pydantic.BaseModel):
    include_all_fees_charged: typing.Optional[bool] = None
    include_fees_charged: typing.Optional[list['ProductFeeType']] = None
    percentage_of_balance: typing.Optional[float] = None


class ProductResponse(pydantic.BaseModel):
    card_product_tokens: list[str]
    classification: "ProductClassification"
    config: "ProductConfig"
    created_time: str
    credit_line: "ProductCreditLine"
    currency_code: "CurrencyCode"
    description: str
    interest_calculation: "InterestCalculation"
    min_payment_calculation: "ProductMinPaymentCalculation"
    min_payment_flat_amount: float
    min_payment_percentage: float
    name: str
    parent_product_token: str
    payment_allocation_order: list["PaymentAllocationOrderEnum"]
    product_sub_type: "ProductSubType"
    product_type: "ProductType"
    status: "ResourceStatus"
    token: str
    updated_time: str
    usage: list["BalanceType"]


class ProductSubType(str, enum.Enum):
    CREDIT_CARD = "CREDIT_CARD"
    SECURED_CARD = "SECURED_CARD"


class ProductType(str, enum.Enum):
    REVOLVING = "REVOLVING"


class ProductsPage(pydantic.BaseModel):
    count: int
    data: list["ProductResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ProgramFundingPage(pydantic.BaseModel):
    count: int
    data: list["ProgramFundingResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ProgramFundingResponse(pydantic.BaseModel):
    amount: float
    created_time: str
    currency_code: "CurrencyCode"
    memo: str
    post_time: str
    short_code: str
    token: str
    updated_time: str


class ProgramGatewayCreateReq(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    custom_header: typing.Optional["ProgramGatewayCustomHeaderCreateReq"] = None
    mtls: typing.Optional[bool] = None
    name: typing.Optional[str] = None
    timeout_millis: typing.Optional[int] = None
    token: typing.Optional[str] = None
    url: typing.Optional[str] = None


class ProgramGatewayCustomHeaderCreateReq(pydantic.BaseModel):
    pass


class ProgramGatewayCustomHeaderResponse(pydantic.BaseModel):
    pass


class ProgramGatewayPage(pydantic.BaseModel):
    count: int
    data: list["ProgramGatewayResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ProgramGatewayResponse(pydantic.BaseModel):
    active: bool
    basic_auth_password: str
    basic_auth_username: str
    created_time: str
    custom_header: "ProgramGatewayCustomHeaderResponse"
    mtls: bool
    name: str
    timeout_millis: int
    token: str
    updated_time: str
    url: str


class ProgramGatewayUpdateReq(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    custom_header: typing.Optional['ProgramGatewayCustomHeaderCreateReq'] = None
    mtls: typing.Optional[bool] = None
    name: typing.Optional[str] = None
    timeout_millis: typing.Optional[int] = None
    token: typing.Optional[str] = None
    url: typing.Optional[str] = None


class ProgramReserveTransactionListResponse(pydantic.BaseModel):
    count: int
    data: list["ProgramReserveTransactionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ProgramTransferListResponse(pydantic.BaseModel):
    count: int
    data: list["ProgramTransferResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ProgramTransferTypeListResponse(pydantic.BaseModel):
    count: int
    data: list["ProgramTransferTypeResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PushToCardDisburseListResponse(pydantic.BaseModel):
    count: int
    data: list["PushToCardDisbursementResponse"]
    end_index: int
    is_more: bool
    start_index: int


class PushToCardListResponse(pydantic.BaseModel):
    count: int
    data: list["PushToCardResponse"]
    end_index: int
    is_more: bool
    start_index: int


class RealTimeFeeGroupListResponse(pydantic.BaseModel):
    count: int
    data: list["RealTimeFeeGroup"]
    end_index: int
    is_more: bool
    start_index: int


class RefundCreateRequest(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional["CurrencyCode"] = None
    description: typing.Optional[str] = None
    method: typing.Optional['RefundMethod'] = None
    payment_source_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional['RefundType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class RefundDetails(pydantic.BaseModel):
    description: typing.Optional[str] = None
    method: typing.Optional['RefundMethod'] = None


class RefundDetailsResponse(pydantic.BaseModel):
    description: str
    method: "RefundMethod"
    status: "RefundStatus"


class RefundMethod(str, enum.Enum):
    ACH = "ACH"
    CHECK = "CHECK"


class RefundResponse(pydantic.BaseModel):
    account_token: str
    amount: float
    created_time: str
    currency_code: "CurrencyCode"
    description: typing.Optional[str] = None
    method: "RefundMethod"
    payment_source_token: typing.Optional[str] = None
    status: "RefundStatus"
    token: str
    type_: "RefundType" = pydantic.Field(alias="type")
    updated_time: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class RefundStatus(str, enum.Enum):
    INITIATED = "INITIATED"
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    SUBMITTED = "SUBMITTED"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    RETURNED = "RETURNED"


class RefundTransitionRequest(pydantic.BaseModel):
    status: typing.Optional['RefundStatus'] = None
    token: typing.Optional[str] = None


class RefundTransitionResponse(pydantic.BaseModel):
    account_token: str
    created_time: str
    refund_token: str
    status: "RefundStatus"
    token: str


class RefundTransitionsPage(pydantic.BaseModel):
    count: int
    data: list["RefundTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class RefundType(str, enum.Enum):
    PAYMENT_REFUND = "PAYMENT_REFUND"
    CREDIT_BALANCE_REFUND = "CREDIT_BALANCE_REFUND"


class RefundsPage(pydantic.BaseModel):
    count: int
    data: list["RefundResponse"]
    end_index: int
    is_more: bool
    start_index: int


class ResourceStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    SENT_FOR_REVISION = "SENT_FOR_REVISION"
    ACTIVE = "ACTIVE"
    REJECTED = "REJECTED"
    ARCHIVED = "ARCHIVED"


class RetryAchPaymentReq(pydantic.BaseModel):
    new_acho_ach_transfer_token: typing.Optional[str] = None
    payment_token: typing.Optional[str] = None


class ReturnedDetails(pydantic.BaseModel):
    return_code: str
    return_reason: str


class ReversalModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    find_original_window_days: typing.Optional[int] = None
    is_advice: typing.Optional[bool] = None
    network_fees: typing.Optional[list["NetworkFeeModel"]] = None
    original_transaction_token: typing.Optional[str] = None
    vcn_data: typing.Optional["VcnDataModel"] = None
    webhook: typing.Optional["Webhook"] = None


class RewardCreateReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    forced: typing.Optional[bool] = None
    note: typing.Optional[str] = None
    token: typing.Optional[str] = None


class RewardResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: float
    applied_to_amount: typing.Optional[float] = None
    created_time: str
    currency_code: "CurrencyCode"
    description: str
    method: typing.Optional["Method"] = None
    note: typing.Optional[str] = None
    token: str
    type_: "RewardType" = pydantic.Field(alias="type")
    updated_time: str
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class RewardType(str, enum.Enum):
    AUTO_CASH_BACK = "AUTO_CASH_BACK"
    CASH_BACK = "CASH_BACK"
    STATEMENT_CREDIT = "STATEMENT_CREDIT"


class ShippingInformationResponse(pydantic.BaseModel):
    care_of_line: str
    method: str
    recipient_address: "FulfillmentAddressResponse"
    return_address: "FulfillmentAddressResponse"


class SimulateRefundTransitionRequest(pydantic.BaseModel):
    status: typing.Optional['RefundStatus'] = None
    token: typing.Optional[str] = None


class Special(pydantic.BaseModel):
    merchant_on_boarding: typing.Optional[bool] = None


class StatementFile(pydantic.BaseModel):
    account_token: str
    closing_date: str
    opening_date: str
    signed_url: str
    statement_summary_token: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class StatementFilePage(pydantic.BaseModel):
    count: int
    data: list["StatementFile"]
    end_index: int
    is_more: bool
    start_index: int


class StatementInterestCharge(pydantic.BaseModel):
    amount: float
    apr_type: str
    apr_value: float
    balance_subject_to_interest_rate: float
    balance_type: str


class StatementInterestChargesPage(pydantic.BaseModel):
    account_token: str
    data: list["StatementInterestCharge"]
    statement_summary_token: str


class StatementPaymentInfo(pydantic.BaseModel):
    created_time: str
    minimum_payment_due: float
    new_statement_balance: float
    payment_cutoff_date: str
    payment_due_date: str
    statement_summary_token: str
    three_year_savings: float
    token: str
    warnings: list["StatementPaymentWarning"]


class StatementPaymentWarning(pydantic.BaseModel):
    disclosure: str
    interest_paid: float
    monthly_payment: float
    pay_off_period: int
    period_type: str
    total_paid: float
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class StatementReward(pydantic.BaseModel):
    created_time: str
    current_billing_cycle_reward: float
    previous_billing_cycle_reward: float
    token: str


class StatementSummary(pydantic.BaseModel):
    account_token: str
    available_credit: float
    closing_balance: float
    closing_date: str
    created_time: str
    credit_limit: typing.Optional[float] = None
    credits: float
    cycle_type: "CycleType"
    days_in_billing_cycle: int
    fees: float
    interest: float
    min_payment_due: typing.Optional[float] = None
    opening_balance: float
    opening_date: str
    past_due_amount: float
    payment_due_date: typing.Optional[str] = None
    payments: float
    program_migration_time: typing.Optional[str] = None
    purchases: float
    remaining_min_payment_due: typing.Optional[float] = None
    remaining_statement_balance: typing.Optional[float] = None
    sda_closing_balance: typing.Optional[float] = None
    sda_opening_balance: typing.Optional[float] = None
    token: str


class StatementSummaryPage(pydantic.BaseModel):
    count: int
    data: list["StatementSummary"]
    end_index: int
    is_more: bool
    start_index: int


class StopOrderListResponse(pydantic.BaseModel):
    count: int
    data: list["StopOrderResponse"]
    end_index: int
    is_more: bool
    start_index: int


class StrongCustomerAuthenticationModel(pydantic.BaseModel):
    acquirer_exemption: str
    issuer_exemption: str


class SubstatusCreateReq(pydantic.BaseModel):
    attributes: typing.Optional[list[dict[str, typing.Any]]] = None
    events: typing.Optional[list['SubstatusEvent']] = None
    resource_token: typing.Optional[str] = None
    resource_type: typing.Optional[str] = None
    substatus: typing.Optional[str] = None
    token: typing.Optional[str] = None


class SubstatusEvent(pydantic.BaseModel):
    channel: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[str] = None


class SubstatusEventResponseDetails(pydantic.BaseModel):
    channel: str
    created_by: typing.Optional[str] = None
    created_time: str
    effective_date: str
    reason: typing.Optional[str] = None
    state: str


class SubstatusPage(pydantic.BaseModel):
    count: int
    data: list["SubstatusResponse"]
    end_index: int
    is_more: bool
    start_index: int


class SubstatusResponse(pydantic.BaseModel):
    attributes: typing.Optional[list[dict[str, typing.Any]]] = None
    created_time: typing.Optional[str] = None
    events: typing.Optional[list["SubstatusEventResponseDetails"]] = None
    is_active: bool
    resource_token: str
    resource_type: str
    state: str
    substatus: str
    token: str
    updated_time: typing.Optional[str] = None


class SubstatusUpdateReq(pydantic.BaseModel):
    channel: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[str] = None


class Success(pydantic.BaseModel):
    success: bool


class SyncStatementAssetReq(pydantic.BaseModel):
    asset_token: typing.Optional[str] = None
    short_code: typing.Optional[str] = None


class TransactionModelListResponse(pydantic.BaseModel):
    count: int
    data: list["TransactionModel"]
    end_index: int
    is_more: bool
    start_index: int


class UnauthorizedError(pydantic.BaseModel):
    error_code: str
    error_message: str


class UserCardHolderListResponse(pydantic.BaseModel):
    count: int
    data: list["CardHolderModel"]
    end_index: int
    is_more: bool
    start_index: int


class UserCardHolderUpdateModel(pydantic.BaseModel):
    account_holder_group_token: typing.Optional[str] = None
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    birth_date: typing.Optional[str] = None
    birth_place: typing.Optional[str] = None
    city: typing.Optional[str] = None
    company: typing.Optional[str] = None
    corporate_card_holder: typing.Optional[bool] = None
    country: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    gender: typing.Optional[str] = None
    honorific: typing.Optional[str] = None
    id_card_expiration_date: typing.Optional[str] = None
    id_card_number: typing.Optional[str] = None
    identifications: typing.Optional[list['IdentificationRequestModel']] = None
    ip_address: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    parent_token: typing.Optional[str] = None
    passport_expiration_date: typing.Optional[str] = None
    passport_number: typing.Optional[str] = None
    password: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    state: typing.Optional[str] = None
    title: typing.Optional[str] = None
    token: typing.Optional[str] = None
    uses_parent_account: typing.Optional[bool] = None


class UserTransitionListResponse(pydantic.BaseModel):
    count: int
    data: list["UserTransitionResponse"]
    end_index: int
    is_more: bool
    start_index: int


class UserTransitionRequest(pydantic.BaseModel):
    channel: typing.Optional[str] = None
    idempotent_hash: typing.Optional[str] = pydantic.Field(
        default=None, alias="idempotentHash"
    )
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class UserTransitionResponse(pydantic.BaseModel):
    channel: str
    created_time: typing.Optional[str] = None
    created_timestamp: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    reason: typing.Optional[str] = None
    reason_code: str
    status: str
    token: str
    user_token: typing.Optional[str] = None


class UserValidationRequest(pydantic.BaseModel):
    birth_date: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    random_name_line1_postfix: typing.Optional[str] = None
    ssn: typing.Optional[str] = None


class UserValidationResponse(pydantic.BaseModel):
    birth_date: bool
    phone: bool
    random_name_line1_postfix: bool
    ssn: bool


class ValidationsRequest(pydantic.BaseModel):
    user: typing.Optional['UserValidationRequest'] = None


class ValidationsResponse(pydantic.BaseModel):
    user: "UserValidationResponse"


class VelocityControlBalance(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: float
    association: typing.Optional["Association"] = None
    currency_code: str
    merchant_scope: typing.Optional["MerchantScope"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: typing.Optional["VelocityWindow"] = None
    velocity_window_start_day: typing.Optional[int] = None
    available: dict[str, typing.Any]


class VelocityControlBalanceListResponse(pydantic.BaseModel):
    count: int
    data: list["VelocityControlBalanceResponse"]
    end_index: int
    is_more: bool
    start_index: int


class VelocityControlBalancePage(pydantic.BaseModel):
    count: int
    data: list["VelocityControlBalance"]
    end_index: int
    is_more: bool
    start_index: int


class VelocityControlListResponse(pydantic.BaseModel):
    count: int
    data: list["VelocityControlResponse"]
    end_index: int
    is_more: bool
    start_index: int


class VelocityControlResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: float
    association: typing.Optional["Association"] = None
    currency_code: str
    merchant_scope: typing.Optional["MerchantScope"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: typing.Optional["VelocityWindow"] = None
    velocity_window_start_day: typing.Optional[int] = None


class VelocityWindow(str, enum.Enum):
    MONTH = "MONTH"


class WebhookEventResendContainerResponse(pydantic.BaseModel):
    unused: str


class WebhookResponseModelListResponse(pydantic.BaseModel):
    count: int
    data: list["WebhookResponseModel"]
    end_index: int
    is_more: bool
    start_index: int


class WebhookUpdateCustomHeaderRequest(pydantic.BaseModel):
    custom_header: typing.Optional[dict[str, typing.Any]] = None


class YearToDate(pydantic.BaseModel):
    account_token: str
    created_time: typing.Optional[str] = None
    statement_token: str
    token: typing.Optional[str] = None
    total_fees: float
    total_interest: float


class AcceptedCountriesModel(pydantic.BaseModel):
    country_codes: list[str]
    created_time: typing.Optional[str] = None
    is_whitelist: bool
    last_modified_time: typing.Optional[str] = None
    name: str
    token: typing.Optional[str] = None


class AccessTokenResponse(pydantic.BaseModel):
    accesstoken_id: typing.Optional[str] = None
    application: typing.Optional["Application"] = None
    expires: str
    master_roles: typing.Optional[list[str]] = None
    one_time: typing.Optional[bool] = None
    token: typing.Optional[str] = None
    token_type: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class Account(pydantic.BaseModel):
    email_address: str
    id: str
    score: str


class AccountBalance(pydantic.BaseModel):
    balances: dict[str, typing.Any]
    default_currency_code: str
    description: str
    impacted_amount: float
    last_updated_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountBalanceResponse(pydantic.BaseModel):
    account_balance: "AccountBalance"


class AccountFunding(pydantic.BaseModel):
    entry_device_type: str
    funding_source: str
    receiver_account_type: str
    receiver_name: str
    reference_id: str
    screening_score: str
    sender_account_number: str
    sender_address: str
    sender_city: str
    sender_country: str
    sender_date_of_birth: str
    sender_name: str
    sender_postal_code: str
    sender_state: str
    transaction_purpose: str
    transaction_type: str


class AccountHolderGroupConfig(pydantic.BaseModel):
    is_reloadable: typing.Optional[bool] = None
    kyc_required: typing.Optional[str] = None
    pre_kyc_controls: typing.Optional['PreKycControls'] = None
    real_time_fee_group_token: typing.Optional[str] = None


class AccountHolderGroupRequest(pydantic.BaseModel):
    config: typing.Optional['AccountHolderGroupConfig'] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AccountHolderGroupResponse(pydantic.BaseModel):
    config: "AccountHolderGroupConfig"
    name: str
    token: str


class AccountHolderGroupUpdateRequest(pydantic.BaseModel):
    config: typing.Optional['AccountHolderGroupConfig'] = None
    name: typing.Optional[str] = None


class AccountNameVerificationModel(pydantic.BaseModel):
    on_file: "AniInformation"
    request: "AniInformation"
    request_type: str
    response: "Response"


class AccountNameVerificationSource(pydantic.BaseModel):
    first_name: str
    last_name: str
    middle_name: str
    on_file: "AniInformation"
    response: "Response"


class AccountOwnerModel(pydantic.BaseModel):
    country_of_birth: str
    dob: str
    email_address: str
    nationality: str
    occupation: str


class AchModel(pydantic.BaseModel):
    account_number: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    bank_name: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    name_on_account: typing.Optional[str] = None
    routing_number: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    verification_notes: typing.Optional[str] = None
    verification_override: typing.Optional[bool] = None


class AchPartnerRequestModel(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    idempotent_hash: typing.Optional[str] = pydantic.Field(
        default=None, alias="idempotentHash"
    )
    is_default_account: typing.Optional[bool] = None
    partner: typing.Optional[str] = None
    partner_account_link_reference_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AchResponseModel(pydantic.BaseModel):
    account_suffix: str
    account_type: str
    active: bool
    bank_name: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    created_time: str
    date_sent_for_verification: typing.Optional[str] = None
    date_verified: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: str
    name_on_account: str
    partner: typing.Optional[str] = None
    partner_account_link_reference_token: typing.Optional[str] = None
    token: str
    user_token: typing.Optional[str] = None
    verification_notes: typing.Optional[str] = None
    verification_override: typing.Optional[bool] = None
    verification_status: typing.Optional[str] = None


class AchVerificationModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    verify_amount1: typing.Optional[float] = None
    verify_amount2: typing.Optional[float] = None


class Acquirer(pydantic.BaseModel):
    city: str
    country_code: str
    institution_country: str
    institution_id_code: str
    merchant_street_address: str
    name: str
    network_international_id: str
    postal_code: str
    retrieval_reference_number: str
    state: str
    street_address: str
    system_trace_audit_number: str


class ActivationActions(pydantic.BaseModel):
    swap_digital_wallet_tokens_from_card_token: typing.Optional[str] = None
    terminate_reissued_source_card: typing.Optional[bool] = None


class AddressVerification(pydantic.BaseModel):
    name: str
    postal_code: str
    street_address: str
    zip: str


class AddressVerificationModel(pydantic.BaseModel):
    on_file: "AvsInformation"
    request: "AvsInformation"
    response: "Response"


class AddressVerificationSource(pydantic.BaseModel):
    on_file: "AvsInformation"
    response: "Response"


class AdsAliasInquiryDetails(pydantic.BaseModel):
    alias_type: str = pydantic.Field(alias="aliasType")
    alias_value: str = pydantic.Field(alias="aliasValue")
    directories: list["AdsDirectoryObject"]
    directories_names: list[str] = pydantic.Field(alias="directoriesNames")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasInquiryFilter(pydantic.BaseModel):
    field: typing.Optional[str] = None
    value: typing.Optional[list[str]] = None


class AdsAliasInquiryRequest(pydantic.BaseModel):
    aliases: typing.Optional[list[str]] = None
    filters: typing.Optional[list["AdsAliasInquiryFilter"]] = None
    transaction_details: typing.Optional["AdsTransactionDetail"] = pydantic.Field(
        default=None, alias="transactionDetails"
    )
    user_details: typing.Optional["AdsAliasInquiryUserDetails"] = pydantic.Field(
        default=None, alias="userDetails"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasInquiryResponse(pydantic.BaseModel):
    details: typing.Optional[list["AdsAliasInquiryDetails"]] = None
    summary: "AdsAliasInquirySummary"


class AdsAliasInquirySummary(pydantic.BaseModel):
    aliases_found: int = pydantic.Field(alias="aliasesFound")
    aliases_not_found: int = pydantic.Field(alias="aliasesNotFound")
    aliases_repeated: int = pydantic.Field(alias="aliasesRepeated")
    aliases_total: int = pydantic.Field(alias="aliasesTotal")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasInquiryUserDetails(pydantic.BaseModel):
    user_name: typing.Optional[str] = pydantic.Field(default=None, alias='userName')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasResolveRequest(pydantic.BaseModel):
    alias_type: typing.Optional[str] = pydantic.Field(default=None, alias='aliasType')
    alias_value: typing.Optional[str] = pydantic.Field(default=None, alias='aliasValue')
    filters: typing.Optional[list["AdsAliasInquiryFilter"]] = None
    transaction_details: typing.Optional["AdsTransactionDetail"] = pydantic.Field(
        default=None, alias="transactionDetails"
    )
    user_details: typing.Optional["AdsAliasInquiryUserDetails"] = pydantic.Field(
        default=None, alias="userDetails"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasResolveResponse(pydantic.BaseModel):
    directory_name: typing.Optional[str] = pydantic.Field(
        default=None, alias="directoryName"
    )
    identification: typing.Optional["AdsIdentification"] = None
    payment_credentials: typing.Optional[list["AdsCardResponse"]] = pydantic.Field(
        default=None, alias="paymentCredentials"
    )
    profile: "AdsProfile"

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasResponse(pydantic.BaseModel):
    alias_type: str = pydantic.Field(alias="aliasType")
    alias_value: str = pydantic.Field(alias="aliasValue")
    consent: "AdsConsent"
    created_on: str = pydantic.Field(alias="createdOn")
    identification: "AdsIdentification"
    last_modified_on: str = pydantic.Field(alias="lastModifiedOn")
    profile: "AdsProfile"
    status: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasResponseYaml(pydantic.BaseModel):
    alias_type: str = pydantic.Field(alias="aliasType")
    alias_value: str = pydantic.Field(alias="aliasValue")
    consent: "AdsConsent"
    created_on: str = pydantic.Field(alias="createdOn")
    identification: "AdsIdentification"
    last_modified_on: str = pydantic.Field(alias="lastModifiedOn")
    profile: "AdsProfile"
    status: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAssociatedIds(pydantic.BaseModel):
    id: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsBillingAddress(pydantic.BaseModel):
    address_line1: typing.Optional[str] = pydantic.Field(
        default=None, alias="addressLine1"
    )
    address_line2: typing.Optional[str] = pydantic.Field(
        default=None, alias="addressLine2"
    )
    building_number: typing.Optional[str] = pydantic.Field(
        default=None, alias="buildingNumber"
    )
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    minor_subdivision: typing.Optional[str] = pydantic.Field(
        default=None, alias="minorSubdivision"
    )
    postal_code: typing.Optional[str] = pydantic.Field(default=None, alias="postalCode")
    state: typing.Optional[str] = None
    street_name: typing.Optional[str] = pydantic.Field(default=None, alias="streetName")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardDetailsRequest(pydantic.BaseModel):
    billing_address: typing.Optional['AdsBillingAddress'] = pydantic.Field(default=None, alias='billingAddress')
    card_token: typing.Optional[str] = pydantic.Field(default=None, alias='cardToken')
    card_type: typing.Optional[str] = pydantic.Field(default=None, alias='cardType')
    currency_code: typing.Optional[str] = pydantic.Field(
        default=None, alias="currencyCode"
    )
    issuer_name: typing.Optional[str] = pydantic.Field(default=None, alias='issuerName')
    name_on_card: typing.Optional[str] = pydantic.Field(default=None, alias='nameOnCard')
    preferred_for: typing.Optional[list[str]] = pydantic.Field(
        default=None, alias="preferredFor"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardResponse(pydantic.BaseModel):
    account_number: str = pydantic.Field(alias="accountNumber")
    account_number_type: typing.Optional[str] = pydantic.Field(
        default=None, alias="accountNumberType"
    )
    billing_address: "AdsBillingAddress" = pydantic.Field(alias="billingAddress")
    card_type: typing.Optional[str] = pydantic.Field(default=None, alias="cardType")
    created_on: typing.Optional[str] = pydantic.Field(default=None, alias="createdOn")
    currency_code: typing.Optional[str] = pydantic.Field(
        default=None, alias="currencyCode"
    )
    expiration_date: typing.Optional[str] = pydantic.Field(
        default=None, alias="expirationDate"
    )
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias="externalId")
    id: typing.Optional[str] = None
    issuer_name: typing.Optional[str] = pydantic.Field(default=None, alias="issuerName")
    last_four_digits: typing.Optional[str] = pydantic.Field(
        default=None, alias="lastFourDigits"
    )
    last_updated_on: typing.Optional[str] = pydantic.Field(
        default=None, alias="lastUpdatedOn"
    )
    name_on_card: typing.Optional[str] = pydantic.Field(
        default=None, alias="nameOnCard"
    )
    preferred_for: typing.Optional[list["AdsPreferredFor"]] = pydantic.Field(
        default=None, alias="preferredFor"
    )
    status: typing.Optional[str] = None
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardResponseYaml(pydantic.BaseModel):
    account_number: str = pydantic.Field(alias="accountNumber")
    account_number_type: typing.Optional[str] = pydantic.Field(
        default=None, alias="accountNumberType"
    )
    billing_address: "AdsBillingAddress" = pydantic.Field(alias="billingAddress")
    card_type: typing.Optional[str] = pydantic.Field(default=None, alias="cardType")
    created_on: typing.Optional[str] = pydantic.Field(default=None, alias="createdOn")
    currency_code: typing.Optional[str] = pydantic.Field(
        default=None, alias="currencyCode"
    )
    expiration_date: typing.Optional[str] = pydantic.Field(
        default=None, alias="expirationDate"
    )
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias="externalId")
    id: typing.Optional[str] = None
    issuer_name: typing.Optional[str] = pydantic.Field(default=None, alias="issuerName")
    last_four_digits: typing.Optional[str] = pydantic.Field(
        default=None, alias="lastFourDigits"
    )
    last_updated_on: typing.Optional[str] = pydantic.Field(
        default=None, alias="lastUpdatedOn"
    )
    name_on_card: typing.Optional[str] = pydantic.Field(
        default=None, alias="nameOnCard"
    )
    preferred_for: typing.Optional[list["AdsPreferredFor"]] = pydantic.Field(
        default=None, alias="preferredFor"
    )
    status: typing.Optional[str] = None
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardsResponse(pydantic.BaseModel):
    get_payment_credentials_response: list["AdsCardResponse"] = pydantic.Field(
        alias="GetPaymentCredentialsResponse"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardsResponseYaml(pydantic.BaseModel):
    get_payment_credentials_response: list["AdsCardResponse"] = pydantic.Field(
        alias="GetPaymentCredentialsResponse"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsConsent(pydantic.BaseModel):
    expiry_date_time: typing.Optional[str] = pydantic.Field(
        default=None, alias="expiryDateTime"
    )
    intermediaries: typing.Optional[list[str]] = None
    presenter: typing.Optional[str] = None
    valid_from_date_time: typing.Optional[str] = pydantic.Field(default=None, alias='validFromDateTime')
    version: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsContactInfo(pydantic.BaseModel):
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCreateAdditionalAliasResponse(pydantic.BaseModel):
    id: str


class AdsCreateAdditionalAliasesRequest(pydantic.BaseModel):
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCreateAliasRequest(pydantic.BaseModel):
    alias_type: typing.Optional[str] = pydantic.Field(default=None, alias='aliasType')
    alias_value: typing.Optional[str] = pydantic.Field(default=None, alias='aliasValue')
    consent: typing.Optional['AdsConsent'] = None
    identification: typing.Optional["AdsIdentification"] = None
    payment_credentials: typing.Optional[list['AdsCardDetailsRequest']] = pydantic.Field(default=None, alias='paymentCredentials')
    profile: typing.Optional['AdsProfile'] = None
    user_token: typing.Optional[str] = pydantic.Field(default=None, alias='userToken')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCreateAliasResponse(pydantic.BaseModel):
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias="externalId")
    id: str
    payment_credentials: typing.Optional[list["AdsPaymentCredentialsResponse"]] = (
        pydantic.Field(default=None, alias="paymentCredentials")
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCreateCardDetailsResponse(pydantic.BaseModel):
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias="externalId")
    id: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCreateReportRequest(pydantic.BaseModel):
    filters: typing.Optional['AdsReportFilters'] = None
    format: typing.Optional[str] = None
    report_type: typing.Optional[str] = pydantic.Field(default=None, alias='reportType')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsDirectoryObject(pydantic.BaseModel):
    directory_name: str = pydantic.Field(alias="directoryName")
    entities: list["AdsEntity"]

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsEntity(pydantic.BaseModel):
    id: str
    preferred_for: list["AdsPreferredFor"] = pydantic.Field(alias="preferredFor")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsGetByExternalIdRequest(pydantic.BaseModel):
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias='externalId')
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsGetByExternalIdResponse(pydantic.BaseModel):
    associated_ids: list["AdsAssociatedIds"] = pydantic.Field(alias="associatedIds")
    id: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsGetReportStatusResponse(pydantic.BaseModel):
    creation_date_time: str = pydantic.Field(alias="creationDateTime")
    data_classification: str = pydantic.Field(alias="dataClassification")
    expiration_date_time: str = pydantic.Field(alias="expirationDateTime")
    file_ids: list[str] = pydantic.Field(alias="fileIds")
    format: str
    id: str
    report_type: str = pydantic.Field(alias="reportType")
    status: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsIdentification(pydantic.BaseModel):
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[str] = None
    verification_details: typing.Optional["AdsVerificationDetails"] = pydantic.Field(
        default=None, alias="verificationDetails"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsPaymentCredentialsResponse(pydantic.BaseModel):
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias="externalId")
    id: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsPreferredFor(pydantic.BaseModel):
    date: typing.Optional[str] = None
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsProfile(pydantic.BaseModel):
    contact_info: typing.Optional[list["AdsContactInfo"]] = pydantic.Field(
        default=None, alias="contactInfo"
    )
    date_of_birth: typing.Optional[str] = pydantic.Field(
        default=None, alias="dateOfBirth"
    )
    first_name: typing.Optional[str] = pydantic.Field(default=None, alias='firstName')
    first_name_local: typing.Optional[str] = pydantic.Field(
        default=None, alias="firstNameLocal"
    )
    last_name: typing.Optional[str] = pydantic.Field(default=None, alias='lastName')
    last_name_local: typing.Optional[str] = pydantic.Field(
        default=None, alias="lastNameLocal"
    )
    middle_name: typing.Optional[str] = pydantic.Field(default=None, alias="middleName")
    middle_name_local: typing.Optional[str] = pydantic.Field(
        default=None, alias="middleNameLocal"
    )
    preferred_name: typing.Optional[str] = pydantic.Field(
        default=None, alias="preferredName"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsReportFileResponse(pydantic.BaseModel):
    operation_type: str = pydantic.Field(alias="operationType")
    operations_count: int = pydantic.Field(alias="operationsCount")
    originator_actor_id: str = pydantic.Field(alias="originatorActorId")
    program_id: str = pydantic.Field(alias="programId")
    status_code: int = pydantic.Field(alias="statusCode")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsReportFilters(pydantic.BaseModel):
    alias_statuses: typing.Optional[list[str]] = pydantic.Field(default=None, alias='aliasStatuses')
    alias_type: typing.Optional[str] = pydantic.Field(default=None, alias='aliasType')
    billing_event_types: typing.Optional[list[str]] = pydantic.Field(
        default=None, alias="billingEventTypes"
    )
    end_date: typing.Optional[str] = pydantic.Field(default=None, alias='endDate')
    start_date: typing.Optional[str] = pydantic.Field(default=None, alias='startDate')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsTransactionDetail(pydantic.BaseModel):
    currency_code: typing.Optional[str] = pydantic.Field(default=None, alias='currencyCode')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsUpdateAliasRequest(pydantic.BaseModel):
    consent: typing.Optional['AdsConsent'] = None
    identification: typing.Optional["AdsIdentification"] = None
    profile: typing.Optional['AdsProfile'] = None


class AdsVerificationDetails(pydantic.BaseModel):
    auth_date_time: typing.Optional[str] = pydantic.Field(default=None, alias='authDateTime')
    auth_method_reference: typing.Optional[str] = pydantic.Field(default=None, alias='authMethodReference')
    creation_date_time: typing.Optional[str] = pydantic.Field(default=None, alias='creationDateTime')
    verified_email: typing.Optional[bool] = pydantic.Field(default=None, alias='verifiedEmail')
    verified_phone: typing.Optional[bool] = pydantic.Field(default=None, alias='verifiedPhone')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class Airline(pydantic.BaseModel):
    depart_date: str
    origination_city: str
    passenger_name: str


class AndroidPushTokenizeRequestData(pydantic.BaseModel):
    display_name: str
    last_digits: str
    network: str
    opaque_payment_card: str
    token_service_provider: str
    user_address: "AndroidPushTokenRequestAddress"


class AniInformation(pydantic.BaseModel):
    card_name: str
    first_name: str
    last_name: str
    middle_name: str


class AtcInformation(pydantic.BaseModel):
    atc_discrepancy_indicator: str
    atc_discrepancy_value: float
    atc_value: float


class AuthControlExemptMidsRequest(pydantic.BaseModel):
    association: typing.Optional["SpendControlAssociation"] = None
    end_time: typing.Optional[str] = None
    merchant_group_token: typing.Optional[str] = None
    mid: typing.Optional[str] = None
    name: typing.Optional[str] = None
    start_time: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AuthControlExemptMidsResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    created: typing.Optional[str] = None
    end_time: typing.Optional[str] = None
    last_updated: typing.Optional[str] = None
    merchant_group_token: typing.Optional[str] = None
    mid: typing.Optional[str] = None
    name: str
    start_time: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AuthControlExemptMidsUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None


class AuthControlMerchantScope(pydantic.BaseModel):
    mcc: typing.Optional[str] = None
    mcc_group: typing.Optional[str] = None
    merchant_group_token: typing.Optional[str] = None
    mid: typing.Optional[str] = None


class AuthControlRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    end_time: typing.Optional[str] = None
    merchant_scope: typing.Optional["AuthControlMerchantScope"] = None
    name: typing.Optional[str] = None
    start_time: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AuthControlResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    end_time: typing.Optional[str] = None
    merchant_scope: typing.Optional["AuthControlMerchantScope"] = None
    name: str
    start_time: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AuthControlUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    end_time: typing.Optional[str] = None
    merchant_scope: typing.Optional["MerchantScope"] = None
    name: typing.Optional[str] = None
    start_time: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AuthRequestModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    card_acceptor: typing.Optional["CardAcceptorModel"] = None
    card_options: typing.Optional["CardOptions"] = None
    card_token: typing.Optional[str] = None
    cash_back_amount: typing.Optional[float] = None
    is_pre_auth: typing.Optional[bool] = None
    mid: typing.Optional[str] = None
    network_fees: typing.Optional[list["NetworkFeeModel"]] = None
    network_metadata: typing.Optional["NetworkMetadata"] = None
    pin: typing.Optional[str] = None
    transaction_options: typing.Optional["TransactionOptions"] = None
    vcn_data: typing.Optional["VcnDataModel"] = None
    webhook: typing.Optional["Webhook"] = None


class AuthorizationAdviceModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    network_fees: typing.Optional[list["NetworkFeeModel"]] = None
    original_transaction_token: typing.Optional[str] = None
    transaction_options: typing.Optional["TransactionOptions"] = None
    vcn_data: typing.Optional["VcnDataModel"] = None
    webhook: typing.Optional["Webhook"] = None


class AutoCommandoModeProgramFundingSourceResponse(pydantic.BaseModel):
    account: str
    active: typing.Optional[bool] = None
    created_time: str
    last_modified_time: str
    name: str
    token: str


class AutoReloadAssociation(pydantic.BaseModel):
    account_template_token: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    card_product_token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class AutoReloadModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    association: typing.Optional["AutoReloadAssociation"] = None
    currency_code: typing.Optional[str] = None
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    order_scope: typing.Optional['OrderScope'] = None
    token: typing.Optional[str] = None


class AutoReloadResponseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    association: typing.Optional["AutoReloadAssociation"] = None
    created_time: str
    currency_code: str
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    last_modified_time: str
    order_scope: "OrderScope"
    token: typing.Optional[str] = None


class AutoReloadUpdateModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    association: typing.Optional['AutoReloadAssociation'] = None
    currency_code: typing.Optional[str] = None
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    order_scope: typing.Optional['OrderScope'] = None
    token: typing.Optional[str] = None


class Available(pydantic.BaseModel):
    amount: float
    days_remaining: typing.Optional[int] = None
    uses: int


class AvsControlOptions(pydantic.BaseModel):
    decline_on_address_number_mismatch: typing.Optional[bool] = None
    decline_on_postal_code_mismatch: typing.Optional[bool] = None
    validate: typing.Optional[bool] = None


class AvsControls(pydantic.BaseModel):
    auth_messages: typing.Optional['AvsControlOptions'] = None
    av_messages: typing.Optional['AvsControlOptions'] = None


class AvsInformation(pydantic.BaseModel):
    postal_code: str
    street_address: str
    zip: str


class BalanceInquiryRequestModel(pydantic.BaseModel):
    account_type: typing.Optional[str] = None
    card_acceptor: typing.Optional['CardAcceptorModel'] = None
    card_token: typing.Optional[str] = None
    mid: typing.Optional[str] = None
    network_fees: typing.Optional[list["NetworkFeeModel"]] = None
    pin: typing.Optional[str] = None
    vcn_data: typing.Optional["VcnDataModel"] = None
    webhook: typing.Optional["Webhook"] = None


class BankAccountFundingSourceModel(pydantic.BaseModel):
    active: bool
    created_time: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)
    account_suffix: str
    account_type: str
    business_token: typing.Optional[str] = None
    name_on_account: str
    routing_number: str
    user_token: typing.Optional[str] = None
    verification_status: str


class BankTransferRequestModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    channel: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    standard_entry_class_code: typing.Optional[str] = None
    statement_descriptor: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transfer_speed: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class BankTransferResponseModel(pydantic.BaseModel):
    amount: float
    batch_number: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    funding_source_token: str
    is_early_funded: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    return_code: typing.Optional[str] = None
    return_reason: typing.Optional[str] = None
    standard_entry_class_code: typing.Optional[str] = None
    statement_descriptor: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transfer_speed: typing.Optional[str] = None
    transitions: typing.Optional[list["BankTransferTransitionResponseModel"]] = None
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class BankTransferTransitionRequestModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    bank_transfer_token: typing.Optional[str] = None
    batch_number: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    program_reserve_token: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    return_code: typing.Optional[str] = None
    reversal_after_45_days: typing.Optional[bool] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None


class BankTransferTransitionResponseModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    bank_transfer_token: str
    batch_number: typing.Optional[str] = None
    channel: str
    created_time: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    program_reserve_token: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    return_code: typing.Optional[str] = None
    return_reason: typing.Optional[str] = None
    reversal_after_45_days: typing.Optional[bool] = None
    status: str
    token: typing.Optional[str] = None
    transaction_jit_token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


class BaseAchRequestModel(pydantic.BaseModel):
    account_number: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    bank_name: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    name_on_account: typing.Optional[str] = None
    routing_number: typing.Optional[str] = None
    token: typing.Optional[str] = None
    verification_notes: typing.Optional[str] = None
    verification_override: typing.Optional[bool] = None


class BaseAchResponseModel(pydantic.BaseModel):
    account_suffix: str
    account_type: str
    active: bool
    bank_name: typing.Optional[str] = None
    created_time: str
    date_sent_for_verification: typing.Optional[str] = None
    date_verified: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: str
    name_on_account: str
    partner: typing.Optional[str] = None
    partner_account_link_reference_token: typing.Optional[str] = None
    token: str
    verification_notes: typing.Optional[str] = None
    verification_override: typing.Optional[bool] = None
    verification_status: typing.Optional[str] = None


class BeneficialOwnerRequest(pydantic.BaseModel):
    birth_place: typing.Optional[str] = None
    dob: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    home: typing.Optional['AddressRequestModel'] = None
    identifications: typing.Optional[list['IdentificationRequestModel']] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    ownership_percentage: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    title: typing.Optional[str] = None


class BeneficialOwnerResponse(pydantic.BaseModel):
    birth_place: str
    email: str
    first_name: str
    getdob: str
    home: "AddressResponseModel"
    identifications: list["IdentificationResponseModel"]
    last_name: str
    middle_name: str
    nationality: str
    ownership_percentage: str
    phone: str
    ssn: str
    title: str


class BulkIssuanceRequest(pydantic.BaseModel):
    card_allocation: typing.Optional[int] = None
    card_product_token: typing.Optional[str] = None
    expedite: typing.Optional[bool] = None
    expiration_offset: typing.Optional["ExpirationOffset"] = None
    fulfillment: typing.Optional['FulfillmentRequest'] = None
    name_line_1_numeric_postfix: typing.Optional[bool] = None
    name_line_1_random_postfix: typing.Optional[bool] = None
    token: typing.Optional[str] = None
    user_association: typing.Optional["UserAssociation"] = None


class BulkIssuanceResponse(pydantic.BaseModel):
    card_allocation: int
    card_fulfillment_time: typing.Optional[str] = None
    card_product_token: str
    cards_processed: typing.Optional[int] = None
    created_time: typing.Optional[str] = None
    expedite: typing.Optional[bool] = None
    expiration_offset: typing.Optional["ExpirationOffset"] = None
    fulfillment: "FulfillmentResponse"
    name_line1_end_index: typing.Optional[int] = None
    name_line1_start_index: typing.Optional[int] = None
    name_line_1_numeric_postfix: typing.Optional[bool] = None
    name_line_1_random_postfix: typing.Optional[bool] = None
    provider_ship_date: typing.Optional[str] = None
    provider_shipping_method: typing.Optional[str] = None
    provider_tracking_number: typing.Optional[str] = None
    token: str
    user_association: typing.Optional["UserAssociation"] = None


class BusinessCardHolderResponse(pydantic.BaseModel):
    account_holder_group_token: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    attestation_consent: typing.Optional[bool] = None
    attestation_date: typing.Optional[str] = None
    attester_name: typing.Optional[str] = None
    attester_title: typing.Optional[str] = None
    authentication: typing.Optional["Authentication"] = None
    beneficial_owner1: typing.Optional["BeneficialOwnerResponse"] = None
    beneficial_owner2: typing.Optional["BeneficialOwnerResponse"] = None
    beneficial_owner3: typing.Optional["BeneficialOwnerResponse"] = None
    beneficial_owner4: typing.Optional["BeneficialOwnerResponse"] = None
    business_name_dba: typing.Optional[str] = None
    business_name_legal: typing.Optional[str] = None
    business_type: typing.Optional[str] = None
    created_time: str
    date_established: typing.Optional[str] = None
    duns_number: typing.Optional[str] = None
    general_business_description: typing.Optional[str] = None
    history: typing.Optional[str] = None
    identifications: typing.Optional[list["IdentificationResponseModel"]] = None
    in_current_location_since: typing.Optional[str] = None
    incorporation: typing.Optional["BusinessIncorporationResponse"] = None
    international_office_locations: typing.Optional[str] = None
    ip_address: typing.Optional[str] = None
    last_modified_time: str
    metadata: typing.Optional[dict[str, typing.Any]] = None
    notes: typing.Optional[str] = None
    office_location: typing.Optional["AddressResponseModel"] = None
    password: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    primary_contact: typing.Optional["PrimaryContactInfoModel"] = None
    proprietor_is_beneficial_owner: typing.Optional[bool] = None
    proprietor_or_officer: typing.Optional["BusinessProprietorResponse"] = None
    status: typing.Optional[str] = None
    taxpayer_id: typing.Optional[str] = None
    token: typing.Optional[str] = None
    website: typing.Optional[str] = None


class BusinessCardHolderUpdate(pydantic.BaseModel):
    account_holder_group_token: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    attestation_consent: typing.Optional[bool] = None
    attestation_date: typing.Optional[str] = None
    attester_name: typing.Optional[str] = None
    attester_title: typing.Optional[str] = None
    beneficial_owner1: typing.Optional['BeneficialOwnerRequest'] = None
    beneficial_owner2: typing.Optional['BeneficialOwnerRequest'] = None
    beneficial_owner3: typing.Optional['BeneficialOwnerRequest'] = None
    beneficial_owner4: typing.Optional['BeneficialOwnerRequest'] = None
    business_name_dba: typing.Optional[str] = None
    business_name_legal: typing.Optional[str] = None
    business_type: typing.Optional[str] = None
    date_established: typing.Optional[str] = None
    duns_number: typing.Optional[str] = None
    general_business_description: typing.Optional[str] = None
    history: typing.Optional[str] = None
    identifications: typing.Optional[list['IdentificationRequestModel']] = None
    in_current_location_since: typing.Optional[str] = None
    incorporation: typing.Optional['BusinessIncorporation'] = None
    international_office_locations: typing.Optional[str] = None
    ip_address: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    notes: typing.Optional[str] = None
    office_location: typing.Optional['AddressRequestModel'] = None
    password: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    primary_contact: typing.Optional['PrimaryContactInfoModel'] = None
    proprietor_is_beneficial_owner: typing.Optional[bool] = None
    proprietor_or_officer: typing.Optional['BusinessProprietor'] = None
    taxpayer_id: typing.Optional[str] = None
    token: typing.Optional[str] = None
    website: typing.Optional[str] = None


class BusinessCardholder(pydantic.BaseModel):
    account_holder_group_token: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    attestation_consent: typing.Optional[bool] = None
    attestation_date: typing.Optional[str] = None
    attester_name: typing.Optional[str] = None
    attester_title: typing.Optional[str] = None
    beneficial_owner1: typing.Optional['BeneficialOwnerRequest'] = None
    beneficial_owner2: typing.Optional['BeneficialOwnerRequest'] = None
    beneficial_owner3: typing.Optional['BeneficialOwnerRequest'] = None
    beneficial_owner4: typing.Optional['BeneficialOwnerRequest'] = None
    business_name_dba: typing.Optional[str] = None
    business_name_legal: typing.Optional[str] = None
    business_type: typing.Optional[str] = None
    date_established: typing.Optional[str] = None
    duns_number: typing.Optional[str] = None
    general_business_description: typing.Optional[str] = None
    history: typing.Optional[str] = None
    identifications: typing.Optional[list['IdentificationRequestModel']] = None
    in_current_location_since: typing.Optional[str] = None
    incorporation: typing.Optional['BusinessIncorporation'] = None
    international_office_locations: typing.Optional[str] = None
    ip_address: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    notes: typing.Optional[str] = None
    office_location: typing.Optional['AddressRequestModel'] = None
    password: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    primary_contact: typing.Optional['PrimaryContactInfoModel'] = None
    proprietor_is_beneficial_owner: typing.Optional[bool] = None
    proprietor_or_officer: typing.Optional['BusinessProprietor'] = None
    taxpayer_id: typing.Optional[str] = None
    token: typing.Optional[str] = None
    website: typing.Optional[str] = None


class BusinessDirectorRequestModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address: typing.Optional['AddressRequestModel'] = None
    birth_date: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    identifications: typing.Optional[list['IdentificationRequestModel']] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    place_of_birth: typing.Optional[str] = None
    title: typing.Optional[str] = None
    token: typing.Optional[str] = None


class BusinessDirectorResponseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address: typing.Optional["AddressResponseModel"] = None
    birth_date: typing.Optional[str] = None
    created_time: str
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    identifications: typing.Optional[list["IdentificationResponseModel"]] = None
    last_modified_time: str
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    place_of_birth: typing.Optional[str] = None
    title: typing.Optional[str] = None
    token: typing.Optional[str] = None


class BusinessIncorporation(pydantic.BaseModel):
    address_registered_under: typing.Optional['AddressRequestModel'] = None
    incorporation_type: typing.Optional[str] = None
    is_public: typing.Optional[bool] = None
    is_regulated_entity: typing.Optional[bool] = None
    name_registered_under: typing.Optional[str] = None
    state_of_incorporation: typing.Optional[str] = None
    stock_symbol: typing.Optional[str] = None


class BusinessIncorporationResponse(pydantic.BaseModel):
    address_registered_under: "AddressResponseModel"
    incorporation_type: str
    is_public: bool
    is_regulated_entity: bool
    name_registered_under: str
    state_of_incorporation: str
    stock_symbol: str


class BusinessMetadata(pydantic.BaseModel):
    metadata: dict[str, typing.Any]


class BusinessProprietor(pydantic.BaseModel):
    alternative_names: typing.Optional[str] = None
    birth_place: typing.Optional[str] = None
    dob: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    home: typing.Optional["AddressRequestModel"] = None
    identifications: typing.Optional[list["IdentificationRequestModel"]] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    title: typing.Optional[str] = None


class BusinessProprietorResponse(pydantic.BaseModel):
    alternative_names: str
    birth_place: str
    dob: str
    email: str
    first_name: str
    home: "AddressResponseModel"
    identifications: list["IdentificationResponseModel"]
    last_name: str
    middle_name: str
    nationality: str
    phone: str
    ssn: str
    title: str


class CardAcceptorModel(pydantic.BaseModel):
    address: typing.Optional[str] = None
    business_registration_id: typing.Optional[str] = None
    business_registration_id_type: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    customer_service_phone: typing.Optional[str] = None
    ecommerce_security_level_indicator: typing.Optional[str] = None
    geographic_coordinates: typing.Optional[str] = None
    legal_business_name: typing.Optional[str] = None
    mcc: typing.Optional[str] = None
    name: typing.Optional[str] = None
    partial_approval_capable: typing.Optional[bool] = None
    phone: typing.Optional[str] = None
    service_geographic_coordinates: typing.Optional[str] = None
    state: typing.Optional[str] = None
    url: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class CardHolderAddressModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address_1: typing.Optional[str] = None
    address_2: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    is_default_address: typing.Optional[bool] = None
    last_name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class CardHolderAddressUpdateModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address_1: typing.Optional[str] = None
    address_2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    is_default_address: typing.Optional[bool] = None
    last_name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class CardHolderModel(pydantic.BaseModel):
    account_holder_group_token: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    birth_date: typing.Optional[str] = None
    birth_place: typing.Optional[str] = None
    city: typing.Optional[str] = None
    company: typing.Optional[str] = None
    corporate_card_holder: typing.Optional[bool] = None
    country: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    gender: typing.Optional[str] = None
    honorific: typing.Optional[str] = None
    id_card_expiration_date: typing.Optional[str] = None
    id_card_number: typing.Optional[str] = None
    identifications: typing.Optional[list['IdentificationRequestModel']] = None
    ip_address: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    parent_token: typing.Optional[str] = None
    passport_expiration_date: typing.Optional[str] = None
    passport_number: typing.Optional[str] = None
    password: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    state: typing.Optional[str] = None
    title: typing.Optional[str] = None
    token: typing.Optional[str] = None
    uses_parent_account: typing.Optional[bool] = None


class CardLifeCycle(pydantic.BaseModel):
    activate_upon_issue: typing.Optional[bool] = None
    card_service_code: typing.Optional[int] = None
    expiration_offset: typing.Optional['ExpirationOffset'] = None
    reloadability: typing.Optional[str] = None
    update_expiration_upon_activation: typing.Optional[bool] = None


class CardMetadata(pydantic.BaseModel):
    metadata: dict[str, typing.Any]


class CardOptions(pydantic.BaseModel):
    billing_address: typing.Optional['BillingAddress'] = None
    card_present: typing.Optional[bool] = None
    cvv: typing.Optional[str] = None
    expiration: typing.Optional[str] = None


class CardPersonalization(pydantic.BaseModel):
    carrier: typing.Optional["Carrier"] = None
    images: typing.Optional["Images"] = None
    perso_type: typing.Optional[str] = None
    text: typing.Optional['Text'] = None


class CardProductConfig(pydantic.BaseModel):
    card_life_cycle: typing.Optional['CardLifeCycle'] = None
    clearing_and_settlement: typing.Optional['ClearingAndSettlement'] = None
    digital_wallet_tokenization: typing.Optional['DigitalWalletTokenization'] = None
    fulfillment: typing.Optional['CardProductFulfillment'] = None
    jit_funding: typing.Optional['JitFunding'] = None
    poi: typing.Optional['Poi'] = None
    selective_auth: typing.Optional['SelectiveAuth'] = None
    special: typing.Optional['Special'] = None
    transaction_controls: typing.Optional['TransactionControls'] = None


class CardProductFulfillment(pydantic.BaseModel):
    all_zero_card_security_code: typing.Optional[bool] = None
    allow_card_creation: typing.Optional[bool] = None
    bin_issue_country: typing.Optional[str] = None
    bin_prefix: typing.Optional[str] = None
    bin_prefixes: typing.Optional[list["BinPrefixRequest"]] = None
    bulk_ship: typing.Optional[bool] = None
    card_personalization: typing.Optional['CardPersonalization'] = None
    enable_offline_pin: typing.Optional[bool] = None
    fulfillment_provider: typing.Optional[str] = None
    package_id: typing.Optional[str] = None
    pan_length: typing.Optional[str] = None
    payment_instrument: typing.Optional[str] = None
    shipping: typing.Optional["Shipping"] = None
    uppercase_name_lines: typing.Optional[bool] = None


class CardProductRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional["CardProductConfig"] = None
    end_date: typing.Optional[str] = None
    name: typing.Optional[str] = None
    start_date: typing.Optional[str] = None
    token: typing.Optional[str] = None


class CardProductResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional["CardProductConfig"] = None
    created_time: str
    end_date: typing.Optional[str] = None
    last_modified_time: str
    name: str
    start_date: str
    token: typing.Optional[str] = None


class CardProductUpdateModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional['CardProductConfig'] = None
    end_date: typing.Optional[str] = None
    name: typing.Optional[str] = None
    start_date: typing.Optional[str] = None


class CardRequest(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    activation_actions: typing.Optional["ActivationActions"] = None
    bulk_issuance_token: typing.Optional[str] = None
    card_product_token: typing.Optional[str] = None
    copy_pin_from_source_card: typing.Optional[bool] = None
    expedite: typing.Optional[bool] = None
    expiration_offset: typing.Optional["ExpirationOffset"] = None
    fulfillment: typing.Optional["CardFulfillmentRequest"] = None
    generate_new_pan: typing.Optional[bool] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    new_pan_from_card_token: typing.Optional[str] = None
    reissue_pan_from_card_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    translate_pin_from_card_token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class CardResponse(pydantic.BaseModel):
    field_3csc: typing.Optional[str] = pydantic.Field(default=None, alias="3csc")
    account_tokens: typing.Optional[list[str]] = None
    activation_actions: typing.Optional["ActivationActions"] = None
    barcode: str
    bulk_issuance_token: typing.Optional[str] = None
    card_product_token: str
    chip_cvv_contactless_number: typing.Optional[str] = None
    chip_cvv_number: typing.Optional[str] = None
    contactless_exemption_counter: typing.Optional[int] = None
    contactless_exemption_total_amount: typing.Optional[float] = None
    contactless_exemption_transaction_currency: typing.Optional[str] = None
    created_time: str
    cvv_number: typing.Optional[str] = None
    expedite: typing.Optional[bool] = None
    expiration: str
    expiration_time: str
    fulfillment: typing.Optional["CardFulfillmentResponse"] = None
    fulfillment_status: str
    instrument_type: typing.Optional[str] = None
    last_four: str
    last_modified_time: str
    metadata: typing.Optional[dict[str, typing.Any]] = None
    new_pan_from_card_token: typing.Optional[str] = None
    pan: str
    pin_is_set: bool
    reissue_pan_from_card_token: typing.Optional[str] = None
    state: str
    state_reason: str
    token: str
    translate_pin_from_card_token: typing.Optional[str] = None
    user: typing.Optional["UserCardHolderResponse"] = None
    user_token: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CardSecurityCodeVerification(pydantic.BaseModel):
    response: "Response"
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CardSwapHash(pydantic.BaseModel):
    new_card_token: str
    previous_card_token: str


class CardTransitionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    sync_state_with_dwts: typing.Optional[bool] = None
    token: typing.Optional[str] = None
    validations: typing.Optional["ValidationsRequest"] = None


class CardTransitionResponse(pydantic.BaseModel):
    barcode: str
    bulk_issuance_token: typing.Optional[str] = None
    card: typing.Optional["CardMetadata"] = None
    card_product_token: str
    card_token: str
    channel: str
    created_time: typing.Optional[str] = None
    created_timestamp: typing.Optional[str] = None
    expedite: typing.Optional[bool] = None
    expiration: str
    expiration_time: str
    fulfillment: typing.Optional["CardFulfillmentRequest"] = None
    fulfillment_status: str
    last_four: str
    new_pan_from_card_token: typing.Optional[str] = None
    pan: str
    pin_is_set: bool
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    reissue_pan_from_card_token: typing.Optional[str] = None
    state: str
    token: str
    type_: str = pydantic.Field(alias="type")
    user: typing.Optional["CardholderMetadata"] = None
    user_token: str
    validations: typing.Optional["ValidationsResponse"] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CardUpdateRequest(pydantic.BaseModel):
    expedite: typing.Optional[bool] = None
    fulfillment: typing.Optional["CardFulfillmentRequest"] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class CardholderAuthenticationData(pydantic.BaseModel):
    acquirer_exemption: list[str]
    authentication_method: str
    authentication_status: str
    cavv_authentication_amount: str
    electronic_commerce_indicator: str
    issuer_exemption: str
    raw_cavv_data: str
    three_ds_data_quality: str
    three_ds_message_version: str
    three_ds_reference_id: str
    verification_result: str
    verification_value_created_by: str


class CardholderBalance(pydantic.BaseModel):
    available_balance: float
    balances: dict[str, typing.Any]
    cached_balance: typing.Optional[float] = None
    credit_balance: float
    currency_code: str
    impacted_amount: typing.Optional[float] = None
    last_updated_time: str
    ledger_balance: float
    pending_credits: float


class CardholderBalances(pydantic.BaseModel):
    gpa: "CardholderBalance"
    links: list["Link"]


class CardholderMetadata(pydantic.BaseModel):
    metadata: dict[str, typing.Any]


class CardholderNoteRequestModel(pydantic.BaseModel):
    created_by: typing.Optional[str] = None
    created_by_user_role: typing.Optional[str] = None
    description: typing.Optional[str] = None
    private: typing.Optional[bool] = None
    token: typing.Optional[str] = None


class CardholderNoteResponseModel(pydantic.BaseModel):
    created_by: str
    created_by_user_role: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    description: str
    last_modified_time: typing.Optional[str] = None
    private: typing.Optional[bool] = None
    token: typing.Optional[str] = None


class CardholderNoteUpdateRequestModel(pydantic.BaseModel):
    description: typing.Optional[str] = None


class CardholderVerification(pydantic.BaseModel):
    result: str
    verification_method: str


class Carrier(pydantic.BaseModel):
    logo_file: typing.Optional[str] = None
    logo_thumbnail_file: typing.Optional[str] = None
    message_file: typing.Optional[str] = None
    message_line: typing.Optional[str] = None
    message_line_2: typing.Optional[str] = None
    template_id: typing.Optional[str] = None


class ChargebackAllocationAckRequest(pydantic.BaseModel):
    chargeback_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class ChargebackFundingSourceModel(pydantic.BaseModel):
    active: bool
    created_time: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)
    credit: bool
    name: str


class ChargebackRequest(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    channel: typing.Optional[str] = None
    credit_user: typing.Optional[bool] = None
    currency_code: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    pre_initiated: typing.Optional[bool] = None
    reason_code: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    regulation_type: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


class ChargebackResponse(pydantic.BaseModel):
    amount: float
    channel: str
    created_time: str
    credit_user: bool
    currency_code: typing.Optional[str] = None
    last_modified_time: str
    memo: typing.Optional[str] = None
    network: str
    network_case_id: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: str
    token: str
    transaction_token: str


class ChargebackTransitionRequest(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    chargeback_token: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    regulation_type: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ChargebackTransitionResponse(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    channel: str
    chargeback_token: str
    created_time: str
    last_modified_time: str
    previous_state: str
    reason: typing.Optional[str] = None
    state: str
    token: str
    transaction_token: typing.Optional[str] = None
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ClearingAndSettlement(pydantic.BaseModel):
    overdraft_destination: typing.Optional[str] = None


class ClickToPayCheckEligibilityResponse(pydantic.BaseModel):
    image_assets: list["MediaContent"]
    is_eligible: bool


class ClickToPayEnrollRequest(pydantic.BaseModel):
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    callback_authentication_type: typing.Optional[str] = None
    callback_secret_for_signature: typing.Optional[str] = None
    callback_url: typing.Optional[str] = None
    card_token: typing.Optional[str] = None
    locale_country: typing.Optional[str] = None
    locale_language: typing.Optional[str] = None
    oauth_bearer_token: typing.Optional[str] = None
    user_details: typing.Optional[list['ClickToPayEnrollRequestUserDetails']] = None
    user_token: typing.Optional[str] = None


class ClickToPayEnrollRequestUserDetails(pydantic.BaseModel):
    email_address: typing.Optional[str] = None
    mobile_number: typing.Optional['ClickToPayEnrollRequestUserMobileNumber'] = None


class ClickToPayEnrollRequestUserMobileNumber(pydantic.BaseModel):
    country_code: typing.Optional[str] = None
    phone_number: typing.Optional[str] = None


class ClickToPayEnrollResponse(pydantic.BaseModel):
    token: str


class ClickToPayStatusResponse(pydantic.BaseModel):
    status: str
    token: str
    token_reference_id: str


class ClientAccessTokenRequest(pydantic.BaseModel):
    application_token: typing.Optional[str] = None
    card_token: typing.Optional[str] = None


class ClientAccessTokenResponse(pydantic.BaseModel):
    application: "Application"
    card_token: str
    created: str
    expires: str
    token: str


class CommandoModeEnables(pydantic.BaseModel):
    auth_controls: typing.Optional[list[str]] = None
    ignore_card_suspended_state: typing.Optional[bool] = None
    program_funding_source: str
    use_cache_balance: typing.Optional[bool] = None
    velocity_controls: typing.Optional[list[str]] = None


class CommandoModeNestedTransition(pydantic.BaseModel):
    channel: str
    commando_enabled: bool
    reason: typing.Optional[str] = None
    username: typing.Optional[str] = None


class CommandoModeResponse(pydantic.BaseModel):
    commando_mode_enables: typing.Optional["CommandoModeEnables"] = None
    created_time: str
    current_state: typing.Optional["CommandoModeNestedTransition"] = None
    last_modified_time: str
    program_gateway_funding_source_token: typing.Optional[str] = None
    real_time_standin_criteria: typing.Optional["RealTimeStandinCriteria"] = None
    token: typing.Optional[str] = None


class CommandoModeTransitionResponse(pydantic.BaseModel):
    commando_mode_token: typing.Optional[str] = None
    created_time: str
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transition: typing.Optional["CommandoModeNestedTransition"] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ControlTokenRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    controltoken_type: typing.Optional[str] = None


class ControlTokenResponse(pydantic.BaseModel):
    control_token: str


class CurrencyConversion(pydantic.BaseModel):
    network: "Network"


class CustomerDueDiligenceRequest(pydantic.BaseModel):
    answer: typing.Optional[str] = None
    question: typing.Optional[str] = None
    token: typing.Optional[str] = None


class CustomerDueDiligenceResponse(pydantic.BaseModel):
    account_token: str
    answer: str
    bank: str
    question: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CustomerDueDiligenceUpdateResponse(pydantic.BaseModel):
    answer: str


class Device(pydantic.BaseModel):
    device_id: str
    ip_address: str
    language_code: str
    location: str
    name: str
    phone_number: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DigitalCommerceAuthenticationProgram(pydantic.BaseModel):
    billing_address_line_1: str
    billing_address_line_2: str
    billing_building_number: str
    billing_city: str
    billing_country_code: str
    billing_postal_code: str
    billing_street_name: str
    billing_subdivision_major: str
    billing_subdivision_minor: str
    email_address: str
    phone_number: str


class DigitalServiceProvider(pydantic.BaseModel):
    cvm_authentication_indicator: str
    cvm_authentication_method: str
    digital_service_indicator: str
    digital_service_provider_identifier_1: str
    digital_service_provider_identifier_2: str
    digital_service_provider_type_1: str
    digital_service_provider_type_2: str
    first_authentication_factor: str
    first_authentication_factor_name: str
    second_authentication_factor: str
    second_authentication_factor_name: str
    token_service_provider_id: str


class DigitalWalletAndroidPayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    device_id: typing.Optional[str] = None
    device_type: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None
    wallet_account_id: typing.Optional[str] = None


class DigitalWalletAndroidPayProvisionResponse(pydantic.BaseModel):
    card_token: str
    created_time: str
    last_modified_time: str
    push_tokenize_request_data: "AndroidPushTokenizeRequestData"


class DigitalWalletApplePayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    certificates: typing.Optional[list[str]] = None
    device_type: typing.Optional[str] = None
    nonce: typing.Optional[str] = None
    nonce_signature: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None


class DigitalWalletApplePayProvisionResponse(pydantic.BaseModel):
    activation_data: str
    card_token: str
    created_time: str
    encrypted_pass_data: str
    ephemeral_public_key: str
    last_modified_time: str


class DigitalWalletSamsungPayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    device_id: typing.Optional[str] = None
    device_type: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None
    wallet_user_id: typing.Optional[str] = None


class DigitalWalletSamsungPayProvisionResponse(pydantic.BaseModel):
    card_token: str
    created_time: str
    last_modified_time: str
    push_tokenize_request_data: "SamsungPushTokenizeRequestData"


class DigitalWalletToken(pydantic.BaseModel):
    address_verification: "AddressVerification"
    card_token: str
    created_time: str
    device: "Device"
    fulfillment_status: str
    issuer_eligibility_decision: str
    last_modified_time: str
    metadata: "DigitalWalletTokenMetadata"
    state: str
    state_reason: str
    token: str
    token_service_provider: "TokenServiceProvider"
    transaction_device: "TransactionDevice"
    user: "UserCardHolderResponse"
    wallet_provider_profile: "WalletProviderProfile"


class DigitalWalletTokenAddressVerification(pydantic.BaseModel):
    validate: typing.Optional[bool] = None


class DigitalWalletTokenHash(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class DigitalWalletTokenMetadata(pydantic.BaseModel):
    cardproduct_preferred_notification_language: str
    issuer_product_config_id: str


class DigitalWalletTokenTransitionRequest(pydantic.BaseModel):
    channel: typing.Optional[str] = None
    digital_wallet_token: typing.Optional['DigitalWalletTokenHash'] = None
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    token_reference_id: typing.Optional[str] = None


class DigitalWalletTokenTransitionResponse(pydantic.BaseModel):
    card_swap: typing.Optional["CardSwapHash"] = None
    channel: str
    created_time: typing.Optional[str] = None
    digital_wallet_token: "DigitalWalletTokenHash"
    fulfillment_status: str
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DigitalWalletXPayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    device_id: typing.Optional[str] = None
    device_type: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None
    token_requestor_id: typing.Optional[str] = None
    wallet_account_id: typing.Optional[str] = None


class DigitalWalletXPayProvisionResponse(pydantic.BaseModel):
    card_token: str
    created_time: str
    last_modified_time: str
    push_tokenize_request_data: "XpayPushTokenizeRequestData"


class DirectDepositAccountResponse(pydantic.BaseModel):
    account_number: str
    allow_immediate_credit: bool
    business_token: str
    created_time: str
    last_modified_time: str
    routing_number: str
    state: str
    token: str
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")
    user_token: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DirectDepositAccountTransitionResponse(pydantic.BaseModel):
    account_token: str
    business_token: str
    channel: str
    created_time: str
    reason: str
    state: str
    token: str
    user_token: str


class DirectDepositFundingSourceModel(pydantic.BaseModel):
    active: bool
    created_time: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)
    name: str


class EarlyFundsRequestModel(pydantic.BaseModel):
    bank_transfer_token: typing.Optional[str] = None


class EchoPingRequest(pydantic.BaseModel):
    payload: typing.Optional[str] = None
    token: typing.Optional[str] = None


class EchoPingResponse(pydantic.BaseModel):
    id: str
    payload: str
    success: bool


class ErrorMessageFromWebPushProvisioningRequest(pydantic.BaseModel):
    error_code: str
    error_message: str


class ExpirationOffset(pydantic.BaseModel):
    unit: typing.Optional[str] = None
    value: typing.Optional[int] = None


class Fee(pydantic.BaseModel):
    amount: float
    created_time: str
    currency_code: str
    last_modified_time: str
    memo: typing.Optional[str] = None
    name: str
    tags: typing.Optional[str] = None
    token: str


class FeeAttributes(pydantic.BaseModel):
    reason: typing.Optional[str] = None
    region: typing.Optional[str] = None
    status: typing.Optional[str] = None
    transaction_type: typing.Optional[str] = None


class FeeDetail(pydantic.BaseModel):
    fee: "Fee"
    memo: typing.Optional[str] = None
    override_amount: typing.Optional[float] = pydantic.Field(
        default=None, alias="overrideAmount"
    )
    tags: typing.Optional[str] = None
    token: str
    transaction_token: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FeeModel(pydantic.BaseModel):
    memo: typing.Optional[str] = None
    override_amount: typing.Optional[float] = pydantic.Field(
        default=None, alias="overrideAmount"
    )
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FeeRefundRequest(pydantic.BaseModel):
    original_fee_transaction_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None


class FeeRefundResponse(pydantic.BaseModel):
    created_time: str
    fee: "Fee"
    memo: typing.Optional[str] = None
    original_fee_transaction_token: typing.Optional[str] = None
    override_amount: typing.Optional[float] = pydantic.Field(
        default=None, alias="overrideAmount"
    )
    state: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: str
    transaction_token: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FeeRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount: typing.Optional[float] = None
    category: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    fee_attributes: typing.Optional["FeeAttributes"] = None
    memo: typing.Optional[str] = None
    name: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FeeResponse(pydantic.BaseModel):
    active: bool
    amount: float
    category: typing.Optional[str] = None
    created_time: str
    currency_code: str
    fee_attributes: typing.Optional["FeeAttributes"] = None
    last_modified_time: str
    memo: typing.Optional[str] = None
    name: str
    tags: typing.Optional[str] = None
    token: str
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FeeTransferRequest(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    fees: typing.Optional[list['FeeModel']] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class FeeTransferResponse(pydantic.BaseModel):
    business_token: str
    created_time: str
    fees: list["FeeDetail"]
    tags: typing.Optional[str] = None
    token: str
    user_token: str


class FeeUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount: typing.Optional[float] = None
    category: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    fee_attributes: typing.Optional['FeeAttributes'] = None
    memo: typing.Optional[str] = None
    name: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FinancialRequestModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    card_acceptor: typing.Optional['CardAcceptorModel'] = None
    card_token: typing.Optional[str] = None
    cash_back_amount: typing.Optional[float] = None
    is_pre_auth: typing.Optional[bool] = None
    mid: typing.Optional[str] = None
    pin: typing.Optional[str] = None
    transaction_options: typing.Optional["TransactionOptions"] = None
    webhook: typing.Optional["Webhook"] = None


class FleetData(pydantic.BaseModel):
    prompt_data: dict[str, typing.Any]
    purchase_type: str


class Flex(pydantic.BaseModel):
    action: str
    eligible: str
    eligible_products: list[str]
    secondary_credential_identifier: str
    selected_product: str


class FraudView(pydantic.BaseModel):
    issuer_processor: "IssuerFraudView"
    network: "NetworkFraudView"
    network_account_intelligence_score: "NetworkAccountIntelligenceScore"


class FulfillmentAddressRequest(pydantic.BaseModel):
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class Funding(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    gateway_log: typing.Optional["GatewayLogModel"] = None
    source: "FundingSourceModel"
    source_address: typing.Optional["CardholderAddressResponse"] = None


class FundingAccountResponseModel(pydantic.BaseModel):
    account_suffix: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    business_token: typing.Optional[str] = None
    created_time: str
    date_sent_for_verification: typing.Optional[str] = None
    date_verified: typing.Optional[str] = None
    exp_date: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: str
    link_partner_account_reference_token: typing.Optional[str] = None
    name_on_account: typing.Optional[str] = None
    partner: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")
    user_token: typing.Optional[str] = None
    verification_notes: typing.Optional[str] = None
    verification_override: typing.Optional[bool] = None
    verification_status: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FundingSourceModel(pydantic.BaseModel):
    active: bool
    created_time: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class GatewayLogModel(pydantic.BaseModel):
    duration: typing.Optional[int] = None
    message: str
    order_number: str
    response: typing.Optional["GatewayResponse"] = None
    timed_out: typing.Optional[bool] = None
    transaction_id: str


class GatewayProgramCustomHeaderUpdateRequest(pydantic.BaseModel):
    custom_header: typing.Optional[dict[str, typing.Any]] = None


class GatewayProgramFundingSourceRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    custom_header: typing.Optional[dict[str, typing.Any]] = None
    name: typing.Optional[str] = None
    oauth_token_provider: typing.Optional["OauthTokenProvider"] = None
    timeout_millis: typing.Optional[int] = None
    token: typing.Optional[str] = None
    url: typing.Optional[str] = None
    use_mtls: typing.Optional[bool] = None


class GatewayProgramFundingSourceResponse(pydantic.BaseModel):
    account: str
    active: typing.Optional[bool] = None
    basic_auth_password: str
    basic_auth_username: str
    created_time: str
    custom_header: dict[str, typing.Any]
    last_modified_time: str
    name: str
    oauth_token_provider: typing.Optional["OauthTokenProvider"] = None
    timeout_millis: int
    token: str
    url: str
    use_mtls: bool
    version: str


class GatewayProgramFundingSourceUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    custom_header: typing.Optional[dict[str, typing.Any]] = None
    name: typing.Optional[str] = None
    oauth_token_provider: typing.Optional["OauthTokenProvider"] = None
    timeout_millis: typing.Optional[int] = None
    url: typing.Optional[str] = None
    use_mtls: typing.Optional[bool] = None


class GatewayResponse(pydantic.BaseModel):
    code: str
    data: typing.Optional["JitProgramResponse"] = None


class Gpa(pydantic.BaseModel):
    reload_amount: typing.Optional[float] = None
    trigger_amount: typing.Optional[float] = None


class GpaRequest(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    business_token: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    fees: typing.Optional[list["FeeModel"]] = None
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class GpaResponse(pydantic.BaseModel):
    amount: float
    business_token: typing.Optional[str] = None
    created_time: str
    currency_code: str
    fees: typing.Optional[list["FeeDetail"]] = None
    funding: "Funding"
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: str
    gateway_message: typing.Optional[str] = None
    gateway_token: typing.Optional[int] = None
    jit_funding: typing.Optional["JitFundingApi"] = None
    last_modified_time: str
    memo: typing.Optional[str] = None
    response: "Response"
    state: str
    tags: typing.Optional[str] = None
    token: str
    transaction_token: str
    user_token: typing.Optional[str] = None


class GpaReturns(pydantic.BaseModel):
    amount: float
    created_time: str
    funding: "Funding"
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: str
    jit_funding: typing.Optional["JitFundingApi"] = None
    last_modified_time: str
    memo: typing.Optional[str] = None
    original_order_token: typing.Optional[str] = None
    response: "Response"
    state: str
    tags: typing.Optional[str] = None
    token: str
    transaction_token: str


class HoldIncrease(pydantic.BaseModel):
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class Images(pydantic.BaseModel):
    card: typing.Optional['ImagesCard'] = None
    carrier: typing.Optional['ImagesCarrier'] = None
    carrier_return_window: typing.Optional['ImagesCarrierReturnWindow'] = None
    signature: typing.Optional['ImagesSignature'] = None


class ImagesCard(pydantic.BaseModel):
    name: typing.Optional[str] = None
    thermal_color: typing.Optional[str] = None


class ImagesCarrierReturnWindow(pydantic.BaseModel):
    name: typing.Optional[str] = None


class ImagesSignature(pydantic.BaseModel):
    name: typing.Optional[str] = None


class InAppProvisioning(pydantic.BaseModel):
    address_verification: typing.Optional['DigitalWalletTokenAddressVerification'] = None
    enabled: typing.Optional[bool] = None


class InstallmentData(pydantic.BaseModel):
    installment_plan_identifier: str


class IssuerFraudView(pydantic.BaseModel):
    fraud_score_reasons: list[str]
    recommended_action: str
    risk_level: str
    riskcontrol_tags: list["RiskcontrolTags"]
    rule_violations: list[str]
    score: int
    triggered_rules: list["TriggeredRule"]


class JitAccountNameVerification(pydantic.BaseModel):
    gateway: "AccountNameVerificationSource"
    issuer: "AccountNameVerificationSource"
    request: "AniInformation"


class JitAddressVerification(pydantic.BaseModel):
    gateway: "AddressVerificationSource"
    issuer: "AddressVerificationSource"
    request: "AvsInformation"


class JitFunding(pydantic.BaseModel):
    paymentcard_funding_source: typing.Optional['JitFundingPaymentcardFundingSource'] = None
    program_funding_source: typing.Optional['JitFundingProgramFundingSource'] = None
    programgateway_funding_source: typing.Optional['JitFundingProgramgatewayFundingSource'] = None


class JitFundingApi(pydantic.BaseModel):
    account_name_verification: typing.Optional["JitAccountNameVerification"] = None
    acting_user_token: typing.Optional[str] = None
    address_verification: typing.Optional["JitAddressVerification"] = None
    amount: float
    anticipated_amount_supported: typing.Optional[bool] = None
    balances: typing.Optional[dict[str, typing.Any]] = None
    business_token: typing.Optional[str] = None
    decline_reason: typing.Optional[str] = None
    incremental_authorization_jit_funding_tokens: typing.Optional[list[str]] = None
    jit_account_name_verification: typing.Optional["JitAccountNameVerification"] = None
    memo: typing.Optional[str] = None
    method: str
    original_jit_funding_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: str
    user_token: str


class JitFundingPaymentcardFundingSource(pydantic.BaseModel):
    enabled: typing.Optional[bool] = None
    refunds_destination: typing.Optional[str] = None


class JitFundingProgramFundingSource(pydantic.BaseModel):
    enabled: typing.Optional[bool] = None
    funding_source_token: typing.Optional[str] = None
    refunds_destination: typing.Optional[str] = None


class JitFundingProgramgatewayFundingSource(pydantic.BaseModel):
    always_fund: typing.Optional[bool] = None
    enabled: typing.Optional[bool] = None
    funding_source_token: typing.Optional[str] = None
    refunds_destination: typing.Optional[str] = None


class JitProgramResponse(pydantic.BaseModel):
    flex: typing.Optional["Flex"] = None
    jit_funding: "JitFundingApi"
    network_metadata: typing.Optional["NetworkMetadata"] = None


class KycRequest(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    manual_override: typing.Optional[bool] = None
    notes: typing.Optional[str] = None
    reference_id: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class KycResponse(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    created_time: str
    last_modified_time: str
    manual_override: typing.Optional[bool] = None
    notes: typing.Optional[str] = None
    reference_id: typing.Optional[str] = None
    result: typing.Optional["Result"] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class Link(pydantic.BaseModel):
    href: str
    method: str
    rel: str


class LoginRequestModel(pydantic.BaseModel):
    email: typing.Optional[str] = None
    password: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class LoginResponseModel(pydantic.BaseModel):
    access_token: "AccessTokenResponse"
    user: "UserCardHolderResponse"


class ManualEntry(pydantic.BaseModel):
    address_verification: typing.Optional['DigitalWalletTokenAddressVerification'] = None
    enabled: typing.Optional[bool] = None


class MccGroupModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional["MCCConfig"] = None
    mccs: typing.Optional[list[dict[str, typing.Any]]] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class MccGroupUpdateModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional['MCCConfig'] = None
    mccs: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None


class MediaContent(pydantic.BaseModel):
    data: str
    height: str
    type_: str = pydantic.Field(alias="type")
    width: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class MerchantGroupRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    mids: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class MerchantGroupResponse(pydantic.BaseModel):
    active: bool
    created_time: str
    last_modified_time: str
    mids: list[str]
    name: str
    token: str


class MerchantGroupUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    mids: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None


class MerchantResponseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    contact: typing.Optional[str] = None
    contact_email: typing.Optional[str] = None
    country: typing.Optional[str] = None
    created_time: str
    last_modified_time: str
    latitude: typing.Optional[float] = None
    longitude: typing.Optional[float] = None
    name: str
    partial_auth_flag: typing.Optional[bool] = None
    phone: typing.Optional[str] = None
    province: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class MerchantScope(pydantic.BaseModel):
    mcc: typing.Optional[str] = None
    mcc_group: typing.Optional[str] = None
    mid: typing.Optional[str] = None


class MoneyInTransaction(pydantic.BaseModel):
    include_credits_types: typing.Optional[list[str]] = None
    include_network_load_types: typing.Optional[list[str]] = None


class Msa(pydantic.BaseModel):
    campaign_token: str
    reload_amount: float
    trigger_amount: float


class Network(pydantic.BaseModel):
    conversion_rate: float
    dynamic_currency_conversion: bool
    original_amount: float
    original_currency_code: str
    settlement_data: "SettlementData"


class NetworkAccountIntelligenceScore(pydantic.BaseModel):
    name: str
    service_type: str
    value: str


class NetworkFeeModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    credit_debit: typing.Optional[str] = None
    currency: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class NetworkFraudView(pydantic.BaseModel):
    account_risk_score: str
    account_risk_score_reason_code: str
    card_not_present_transaction_risk_score: str
    dii_score: str
    dii_score_reason_code: str
    transaction_account_attack_intelligence_score: str
    transaction_risk_score: int
    transaction_risk_score_reason_code: str
    transaction_risk_score_reason_description: str


class NetworkMetadata(pydantic.BaseModel):
    account_identification_1: typing.Optional[str] = None
    incoming_response_code: typing.Optional[str] = None
    message_reason_code: typing.Optional[str] = None
    network_funding_txn_type: typing.Optional[str] = None
    outgoing_response_code: typing.Optional[str] = None
    product_id: typing.Optional[str] = None
    program_id: typing.Optional[str] = None
    spend_qualifier: typing.Optional[str] = None
    surcharge_free_atm_network: typing.Optional[str] = None
    terminal_verification_results: typing.Optional[str] = None


class OauthTokenProvider(pydantic.BaseModel):
    audience: typing.Optional[str] = None
    authentication_method: typing.Optional[str] = None
    client_id: typing.Optional[str] = None
    client_secret: typing.Optional[str] = None
    scope: typing.Optional[str] = None
    token_max_life_minutes: typing.Optional[int] = None
    url: typing.Optional[str] = None


class OneTimeRequestModel(pydantic.BaseModel):
    email: typing.Optional[str] = None
    password: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class OrderScope(pydantic.BaseModel):
    gpa: typing.Optional['Gpa'] = None


class OriginalCredit(pydantic.BaseModel):
    deferred_hold_by: str
    entry_device_type: str
    fast_funds_enabled: bool
    funding_source: str
    reference_id: str
    screening_score: str
    sender_account_number: str
    sender_account_type: str
    sender_address: str
    sender_city: str
    sender_country: str
    sender_date_of_birth: str
    sender_name: str
    sender_postal_code: str
    sender_state: str
    transaction_purpose: str
    transaction_type: str


class OriginalCreditSenderData(pydantic.BaseModel):
    deferred_hold_by: typing.Optional[str] = None
    fast_funds_enabled: typing.Optional[bool] = None
    funding_source: typing.Optional[str] = None
    sender_account_number: typing.Optional[str] = None
    sender_account_type: typing.Optional[str] = None
    sender_address: typing.Optional[str] = None
    sender_city: typing.Optional[str] = None
    sender_country: typing.Optional[str] = None
    sender_name: typing.Optional[str] = None
    sender_reference_number: typing.Optional[str] = None
    sender_state: typing.Optional[str] = None
    transaction_purpose: typing.Optional[str] = None
    unique_transaction_reference_number: typing.Optional[str] = None
    visa_transaction_purpose: typing.Optional[str] = None


class OrignalcreditRequestModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    card_acceptor: typing.Optional["CardAcceptorModel"] = None
    card_token: typing.Optional[str] = None
    mid: typing.Optional[str] = None
    screening_score: typing.Optional[str] = None
    sender_data: typing.Optional["OriginalCreditSenderData"] = None
    transaction_purpose: typing.Optional[str] = pydantic.Field(
        default=None, alias="transactionPurpose"
    )
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    webhook: typing.Optional["Webhook"] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class OtherPoi(pydantic.BaseModel):
    allow: typing.Optional[bool] = None
    card_presence_required: typing.Optional[bool] = None
    cardholder_presence_required: typing.Optional[bool] = None
    track1_discretionary_data: typing.Optional[str] = None
    track2_discretionary_data: typing.Optional[str] = None
    use_static_pin: typing.Optional[bool] = None


class PanRequest(pydantic.BaseModel):
    cvv_number: typing.Optional[str] = None
    expiration: typing.Optional[str] = None
    pan: typing.Optional[str] = None


class PanResponse(pydantic.BaseModel):
    card_token: str
    created_time: str
    last_modified_time: str
    user_token: str


class PasswordUpdateModel(pydantic.BaseModel):
    current_password: typing.Optional[str] = None
    new_password: typing.Optional[str] = None


class PaymentCardFundingSourceModel(pydantic.BaseModel):
    active: bool
    created_time: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)
    account_suffix: str
    account_type: str
    business_token: typing.Optional[str] = None
    exp_date: str
    user_token: typing.Optional[str] = None


class PaymentCardResponseModel(pydantic.BaseModel):
    account_suffix: str
    account_type: str
    active: bool
    business_token: typing.Optional[str] = None
    created_time: str
    exp_date: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class PaymentFacilitatorModel(pydantic.BaseModel):
    city: str
    country_code: str
    postal_code: str
    state: str
    street_address: str


class PeerTransferRequest(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    recipient_business_token: typing.Optional[str] = None
    recipient_user_token: typing.Optional[str] = None
    sender_business_token: typing.Optional[str] = None
    sender_user_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class PeerTransferResponse(pydantic.BaseModel):
    amount: float
    created_time: str
    currency_code: str
    memo: typing.Optional[str] = None
    recipient_business_token: typing.Optional[str] = None
    recipient_user_token: typing.Optional[str] = None
    sender_business_token: typing.Optional[str] = None
    sender_user_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: str


class PinRequest(pydantic.BaseModel):
    control_token: typing.Optional[str] = None
    pin: typing.Optional[str] = None


class PinRevealRequest(pydantic.BaseModel):
    cardholder_verification_method: typing.Optional[str] = None
    control_token: typing.Optional[str] = None


class PingResponse(pydantic.BaseModel):
    env: str
    id: str
    revision: str
    success: bool
    timestamp: str
    version: str


class Poi(pydantic.BaseModel):
    atm: typing.Optional[bool] = None
    ecommerce: typing.Optional[bool] = None
    other: typing.Optional['OtherPoi'] = None


class Pos(pydantic.BaseModel):
    card_data_input_capability: str
    card_holder_presence: bool
    card_presence: bool
    cardholder_authentication_method: str
    country_code: str
    county: str
    is_installment: bool
    is_recurring: bool
    pan_entry_mode: str
    partial_approval_capable: bool
    pin_entry_mode: str
    pin_present: bool
    purchase_amount_only: bool
    special_condition_indicator: str
    state: str
    terminal_attendance: str
    terminal_id: str
    terminal_location: str
    terminal_type: str
    transaction_initiated_by: str
    transaction_initiated_category: str
    zip: str


class PreKycControls(pydantic.BaseModel):
    balance_max: typing.Optional[float] = None
    cash_access_enabled: typing.Optional[bool] = None
    enable_non_program_loads: typing.Optional[bool] = None
    international_enabled: typing.Optional[bool] = None
    is_reloadable_pre_kyc: typing.Optional[bool] = None


class PrecedingTransaction(pydantic.BaseModel):
    amount: float
    token: str


class Program(pydantic.BaseModel):
    long_code: str
    program_id: str
    short_code: str


class ProgramFundingSourceModel(pydantic.BaseModel):
    active: bool
    created_time: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)
    name: str


class ProgramFundingSourceRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class ProgramFundingSourceResponse(pydantic.BaseModel):
    account: str
    active: typing.Optional[bool] = None
    created_time: str
    last_modified_time: str
    name: str
    token: str


class ProgramFundingSourceUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    name: typing.Optional[str] = None


class ProgramGatewayFundingSourceModel(pydantic.BaseModel):
    active: bool
    created_time: str
    is_default_account: bool
    last_modified_time: str
    token: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)
    name: str


class ProgramReserveAccountBalance(pydantic.BaseModel):
    available_balance: float
    balances: dict[str, typing.Any]
    credit_balance: float
    currency_code: str
    ledger_balance: float
    pending_credits: float


class ProgramReserveDepositRequest(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional[str] = None
    idempotent_hash: typing.Optional[str] = pydantic.Field(
        default=None, alias="idempotentHash"
    )
    is_collateral: typing.Optional[bool] = None
    memo: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ProgramReserveTransactionResponse(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    created_time: str
    currency_code: typing.Optional[str] = None
    is_collateral: typing.Optional[bool] = None
    last_modified_time: str
    memo: typing.Optional[str] = None
    state: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ProgramTransfer(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    business_token: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    fees: typing.Optional[list["FeeModel"]] = None
    memo: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class ProgramTransferResponse(pydantic.BaseModel):
    amount: float
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: str
    fees: typing.Optional[list["FeeDetail"]] = None
    jit_funding: typing.Optional["JitFundingApi"] = None
    memo: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: str
    type_token: str
    user_token: typing.Optional[str] = None


class ProgramTransferTypeRequest(pydantic.BaseModel):
    memo: typing.Optional[str] = None
    program_funding_source_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class ProgramTransferTypeResponse(pydantic.BaseModel):
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    program_funding_source_token: str
    tags: typing.Optional[str] = None
    token: str


class ProvisioningControls(pydantic.BaseModel):
    dwt_tar_avs_decline_on_address_number_mismatch: typing.Optional[bool] = None
    dwt_tar_avs_decline_on_postal_code_mismatch: typing.Optional[bool] = None
    dwt_use_card_status_during_auth: typing.Optional[bool] = None
    dwt_verify_atc_during_auth: typing.Optional[bool] = None
    enable_discretionary_data_during_tar: typing.Optional[bool] = None
    force_yellow_path_for_card_product: typing.Optional[bool] = None
    in_app_provisioning: typing.Optional['InAppProvisioning'] = None
    manual_entry: typing.Optional['ManualEntry'] = None
    wallet_provider_card_on_file: typing.Optional['WalletProviderCardOnFile'] = None
    web_push_provisioning: typing.Optional['WebPushProvisioning'] = None


class PushToCardDisburseRequest(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    payment_instrument_token: typing.Optional[str] = None
    soft_descriptor: typing.Optional["PTCSoftDescriptor"] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class PushToCardDisbursementResponse(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    created_time: str
    currency_code: typing.Optional[str] = None
    last_modified_time: str
    memo: typing.Optional[str] = None
    payment_instrument_token: typing.Optional[str] = None
    status: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class PushToCardRequest(pydantic.BaseModel):
    address_1: typing.Optional[str] = None
    address_2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    cvv: typing.Optional[str] = None
    exp_date: typing.Optional[str] = None
    name_on_card: typing.Optional[str] = None
    pan: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class PushToCardResponse(pydantic.BaseModel):
    address_1: typing.Optional[str] = None
    address_2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    created_time: str
    exp_date: typing.Optional[str] = None
    fast_fund_transfer_eligible: typing.Optional[bool] = None
    gambling_fund_transfer_eligible: typing.Optional[bool] = None
    last_four: typing.Optional[str] = None
    last_modified_time: str
    last_name: typing.Optional[str] = None
    name_on_card: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None


class RealTimeFeeGroup(pydantic.BaseModel):
    active: bool
    created_time: typing.Optional[str] = None
    fee_tokens: typing.Optional[list[str]] = None
    last_modified_time: typing.Optional[str] = None
    name: str
    token: str


class RealTimeFeeGroupCreateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    fee_tokens: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class RealTimeFeeGroupRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    fee_tokens: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None


class RealTimeStandinCriteria(pydantic.BaseModel):
    enabled: bool
    include_application_errors: bool
    include_connection_errors: bool
    include_response_timeouts: bool


class RealtimeFeeTransferRequest(pydantic.BaseModel):
    fee: typing.Optional['FeeModel'] = None
    original_transaction_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class RequestForApplePayWppJwt(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, alias="req-sys-id")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class RequestForWppParameters(pydantic.BaseModel):
    card_token: typing.Optional[str] = None


class ResetUserPasswordEmailModel(pydantic.BaseModel):
    email: typing.Optional[str] = None


class ResetUserPasswordModel(pydantic.BaseModel):
    new_password: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class Response(pydantic.BaseModel):
    additional_information: typing.Optional[str] = None
    code: str
    memo: typing.Optional[str] = None


class Result(pydantic.BaseModel):
    codes: list["ResultCode"]
    status: str


class ResultCode(pydantic.BaseModel):
    code: str
    message: str


class RiskAssessment(pydantic.BaseModel):
    score: str
    version: str


class RiskcontrolTags(pydantic.BaseModel):
    rule_name: str
    tag: str
    values: list[str]


class SamsungPushTokenizeRequestData(pydantic.BaseModel):
    card_type: str
    display_name: str
    extra_provision_payload: str
    last_digits: str
    network: str
    token_service_provider: str


class SelectiveAuth(pydantic.BaseModel):
    dmd_location_sensitivity: typing.Optional[int] = None
    enable_regex_search_chain: typing.Optional[bool] = None
    sa_mode: typing.Optional[int] = None


class SendingProvisioningDataToGooglePayBackendRequest(pydantic.BaseModel):
    card_setting: typing.Optional[int] = None
    card_token: typing.Optional[str] = None
    client_session_id: typing.Optional[str] = None
    integrator_id: typing.Optional[str] = None
    public_device_id: typing.Optional[str] = None
    public_wallet_id: typing.Optional[str] = None
    server_session_id: typing.Optional[str] = None
    token_setting: typing.Optional[int] = None


class SettlementData(pydantic.BaseModel):
    amount: float
    conversion_rate: float
    currency_code: str


class Shipping(pydantic.BaseModel):
    care_of_line: typing.Optional[str] = None
    method: typing.Optional[str] = None
    recipient_address: typing.Optional['FulfillmentAddressRequest'] = None
    return_address: typing.Optional['FulfillmentAddressRequest'] = None


class SimulationResponseModel(pydantic.BaseModel):
    raw_iso8583: dict[str, typing.Any]
    transaction: "TransactionModel"


class SpendControlAssociation(pydantic.BaseModel):
    account_template_token: typing.Optional[str] = None
    card_product_token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class SsnResponseModel(pydantic.BaseModel):
    nin: str
    sin: str
    ssn: str
    tin: str


class StopOrderRequest(pydantic.BaseModel):
    duration: typing.Optional[int] = None
    duration_unit: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    stop_reason: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


class StopOrderResponse(pydantic.BaseModel):
    card_token: str
    created_time: str
    duration: int
    duration_unit: str
    expiry_time: str
    last_modified_time: str
    merchant_id: str
    merchant_name: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    status: str
    stop_order_token: str
    stop_reason: str
    transaction_token: str
    update_reason: typing.Optional[str] = None
    user_token: str


class StopOrderUpdateRequest(pydantic.BaseModel):
    duration: typing.Optional[int] = None
    duration_unit: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    status: typing.Optional[str] = None
    update_reason: typing.Optional[str] = None


class StoreResponseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address1: str
    address2: typing.Optional[str] = None
    city: str
    contact: typing.Optional[str] = None
    contact_email: typing.Optional[str] = None
    country: typing.Optional[str] = None
    created_time: str
    keyed_auth_cvv_enforced: typing.Optional[bool] = None
    last_modified_time: str
    latitude: typing.Optional[float] = None
    longitude: typing.Optional[float] = None
    merchant_token: str
    mid: str
    name: str
    network_mid: typing.Optional[str] = None
    partial_approval_capable: typing.Optional[bool] = None
    partial_auth_flag: typing.Optional[bool] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    province: typing.Optional[str] = None
    state: str
    token: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class StrongCustomerAuthenticationLimits(pydantic.BaseModel):
    cavv_authentication_amount_incremental_percentage: typing.Optional[str] = None
    enable_biometric_bypass_sca_contactless: typing.Optional[bool] = None
    enable_cavv_authentication_amount_validation: typing.Optional[bool] = None
    enable_issuer_tra_exemption: typing.Optional[bool] = None
    sca_contactless_cumulative_amount_limit: typing.Optional[float] = None
    sca_contactless_transaction_limit: typing.Optional[float] = None
    sca_contactless_transactions_count_limit: typing.Optional[int] = None
    sca_contactless_transactions_currency: typing.Optional[str] = None
    sca_lvp_cumulative_amount_limit: typing.Optional[float] = None
    sca_lvp_transaction_limit: typing.Optional[float] = None
    sca_lvp_transactions_count_limit: typing.Optional[int] = None
    sca_lvp_transactions_currency: typing.Optional[str] = None
    sca_tra_exemption_amount_limit: typing.Optional[float] = None


class Tag(pydantic.BaseModel):
    name: str
    value: str


class TerminalModel(pydantic.BaseModel):
    card_presence: str
    cardholder_presence: str
    partial_approval_capable: str
    pin_present: str
    special_condition_indicator: str
    tid: str
    transaction_initiated_by: str
    transaction_initiated_category: str


class Text(pydantic.BaseModel):
    name_line_1: typing.Optional['TextValue'] = None
    name_line_2: typing.Optional["TextValue"] = None
    name_line_3: typing.Optional["TextValue"] = None


class TextValue(pydantic.BaseModel):
    value: typing.Optional[str] = None


class TokenRequest(pydantic.BaseModel):
    account_number: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    cvv_number: typing.Optional[str] = None
    exp_date: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    postal_code: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class TokenServiceProvider(pydantic.BaseModel):
    correlation_id: typing.Optional[str] = None
    pan_reference_id: str
    token_assurance_level: typing.Optional[str] = None
    token_eligibility_decision: typing.Optional[str] = None
    token_expiration: typing.Optional[str] = None
    token_pan: typing.Optional[str] = None
    token_reference_id: typing.Optional[str] = None
    token_requestor_id: typing.Optional[str] = None
    token_requestor_name: typing.Optional[str] = None
    token_score: typing.Optional[str] = None
    token_service_provider_id: typing.Optional[str] = None
    token_type: typing.Optional[str] = None


class TokenUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    exp_date: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None


class TransactionCardAcceptor(pydantic.BaseModel):
    address: str
    business_registration_id: str
    business_registration_id_type: str
    city: str
    country_code: str
    country_of_origin: str
    customer_service_phone: str
    geographic_coordinates: str
    independent_sales_organization_id: str
    legal_business_name: str
    mcc: str
    mcc_groups: list[str]
    merchant_tax_id: str
    merchant_vat_registration_id: str
    mid: str
    name: str
    network_assigned_id: str
    network_mid: str
    payment_facilitator_id: str
    payment_facilitator_name: str
    phone: str
    poi: "TerminalModel"
    postal_code: str
    service_geographic_coordinates: str
    special_merchant_id: str
    state: str
    sub_merchant_id: str
    transfer_service_provider_name: str
    url: str


class TransactionControls(pydantic.BaseModel):
    accepted_countries_token: typing.Optional[str] = None
    address_verification: typing.Optional['AvsControls'] = None
    allow_chip_fallback: typing.Optional[bool] = None
    allow_first_pin_set_via_financial_transaction: typing.Optional[bool] = None
    allow_gpa_auth: typing.Optional[bool] = None
    allow_mcc_group_authorization_controls: typing.Optional[bool] = None
    allow_network_load: typing.Optional[bool] = None
    allow_network_load_card_activation: typing.Optional[bool] = None
    allow_quasi_cash: typing.Optional[bool] = None
    always_require_icc: typing.Optional[bool] = None
    always_require_pin: typing.Optional[bool] = None
    enable_cardholder_verification_biometric_in_payload: typing.Optional[bool] = None
    enable_credit_service: typing.Optional[bool] = None
    enable_partial_auth_approval: typing.Optional[bool] = None
    ignore_card_suspended_state: typing.Optional[bool] = None
    notification_language: typing.Optional[str] = None
    quasi_cash_exempt_merchant_group_token: typing.Optional[str] = None
    quasi_cash_exempt_mids: typing.Optional[str] = None
    require_card_not_present_card_security_code: typing.Optional[bool] = None
    strong_customer_authentication_limits: typing.Optional['StrongCustomerAuthenticationLimits'] = None


class TransactionDevice(pydantic.BaseModel):
    binding_id: str
    ip_address: str
    location: str
    phone_number: str


class TransactionMetadata(pydantic.BaseModel):
    airline: "Airline"
    authorization_life_cycle: int
    cross_border_transaction: bool
    is_deferred_authorization: bool
    is_lodging_auto_rental: bool
    lodging_auto_rental_start_date: str
    memo: str
    moto_indicator: str
    one_leg_out: bool
    payment_channel: str
    special_purchase_id: str
    transaction_category: str
    transit: "Transit"


class TransactionModel(pydantic.BaseModel):
    account_funding: typing.Optional["AccountFunding"] = None
    account_name_verification: typing.Optional["AccountNameVerificationModel"] = None
    account_owner: typing.Optional["AccountOwnerModel"] = None
    accounts: typing.Optional[list["AccountBalance"]] = None
    acquirer: typing.Optional["Acquirer"] = None
    acquirer_fee_amount: typing.Optional[float] = None
    acquirer_reference_data: typing.Optional[str] = None
    acquirer_reference_id: typing.Optional[str] = None
    acting_user_token: str
    address_verification: typing.Optional["AddressVerificationModel"] = None
    advice_reason_code: typing.Optional[str] = None
    advice_reason_details: typing.Optional[str] = None
    amount: float
    amount_to_be_released: typing.Optional[float] = None
    anticipated_amount: typing.Optional[float] = None
    approval_code: typing.Optional[str] = None
    atc_information: typing.Optional["ATCInformationModel"] = None
    authorization_expiration: typing.Optional[str] = None
    auto_reload: typing.Optional["AutoReloadModel"] = None
    bank_transfer_token: typing.Optional[str] = None
    batch_number: typing.Optional[str] = None
    billpay: typing.Optional["BillPayResponse"] = None
    business: typing.Optional["BusinessMetadata"] = None
    business_token: typing.Optional[str] = None
    card: typing.Optional["CardResponse"] = None
    card_acceptor: typing.Optional["TransactionCardAcceptor"] = None
    card_holder_model: typing.Optional["UserCardHolderResponse"] = None
    card_product_token: typing.Optional[str] = None
    card_security_code_verification: typing.Optional["CardSecurityCodeVerification"] = (
        None
    )
    card_token: typing.Optional[str] = None
    cardholder_authentication_data: typing.Optional["CardholderAuthenticationData"] = (
        None
    )
    cardholder_impact: typing.Optional[bool] = None
    cardholder_verification: typing.Optional["CardholderVerification"] = None
    cash_back_amount: typing.Optional[float] = None
    cashloads_direct: typing.Optional["CashloadsResponseModel"] = None
    chargeback: typing.Optional["ChargebackResponse"] = None
    clearing_record_sequence_number: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    currency_conversion: typing.Optional["CurrencyConversion"] = None
    deferred_settlement_days: typing.Optional[str] = None
    digital_commerce_authentication_indicator: typing.Optional[str] = None
    digital_commerce_authentication_program: typing.Optional[
        "DigitalCommerceAuthenticationProgram"
    ] = None
    digital_wallet_token: typing.Optional["DigitalWalletToken"] = None
    digital_wallet_token_transaction_service_provider_info: typing.Optional[
        "DigitalServiceProvider"
    ] = None
    direct_deposit: typing.Optional["DepositDepositResponse"] = None
    dispute: typing.Optional["DisputeModel"] = None
    duration: typing.Optional[int] = None
    enhanced_data_token: typing.Optional[str] = None
    estimated_authorization: typing.Optional[bool] = None
    fee: typing.Optional["Fee"] = None
    fee_transfer: typing.Optional["FeeTransferResponse"] = None
    fees: typing.Optional[list["NetworkFeeModel"]] = None
    fleet_data: typing.Optional["FleetData"] = None
    flex: typing.Optional["Flex"] = None
    fraud: typing.Optional["FraudView"] = None
    from_account: typing.Optional[str] = None
    from_account_token: typing.Optional[str] = None
    gpa: typing.Optional["CardholderBalance"] = None
    gpa_order: typing.Optional["GpaResponse"] = None
    gpa_order_unload: typing.Optional["GpaReturns"] = None
    identifier: typing.Optional[str] = None
    incremental_authorization_transaction_tokens: typing.Optional[list[str]] = None
    installment_data: typing.Optional["InstallmentData"] = None
    interchange_rate_descriptor: typing.Optional[str] = None
    is_final_clearing: typing.Optional[bool] = None
    is_preauthorization: typing.Optional[bool] = None
    isa_indicator: typing.Optional[str] = pydantic.Field(
        default=None, alias="isaIndicator"
    )
    issuer_interchange_amount: typing.Optional[float] = None
    issuer_payment_node: typing.Optional[str] = None
    issuer_received_time: typing.Optional[str] = None
    local_transaction_date: typing.Optional[str] = None
    merchant: typing.Optional["MerchantResponseModel"] = None
    merchant_initiated_original_trace_id: typing.Optional[str] = None
    multi_clearing_sequence_count: typing.Optional[str] = None
    multi_clearing_sequence_number: typing.Optional[str] = None
    national_net_cpd_of_original: typing.Optional[str] = None
    network: typing.Optional[str] = None
    network_metadata: typing.Optional["NetworkMetadata"] = None
    network_reference_id: typing.Optional[str] = None
    network_transaction_lifecycle_id: typing.Optional[str] = None
    original_credit: typing.Optional["OriginalCredit"] = None
    original_network_transaction_lifecycle_id: typing.Optional[str] = None
    original_transaction_token: typing.Optional[str] = None
    payment_facilitator: typing.Optional["PaymentFacilitatorModel"] = None
    peer_transfer: typing.Optional["PeerTransferResponse"] = None
    polarity: typing.Optional[str] = None
    pos: typing.Optional["Pos"] = None
    preceding_related_transaction_token: typing.Optional[str] = None
    preceding_transaction: typing.Optional["PrecedingTransaction"] = None
    program: typing.Optional["Program"] = None
    program_reserve_deposit_info: typing.Optional[
        "ProgramReserveTransactionResponse"
    ] = None
    program_transfer: typing.Optional["ProgramTransferResponse"] = None
    real_time_fee_group: typing.Optional["RealTimeFeeGroup"] = None
    reconciliation_cycle: typing.Optional[str] = None
    relay_resistance_protocol_result: typing.Optional[str] = None
    request_amount: typing.Optional[float] = None
    response: typing.Optional["Response"] = None
    settlement_date: typing.Optional[str] = None
    settlement_indicator: typing.Optional[str] = None
    standin_approved_by: typing.Optional[str] = None
    standin_by: typing.Optional[str] = None
    standin_reason: typing.Optional[str] = None
    state: str
    store: typing.Optional["StoreResponseModel"] = None
    strong_customer_authentication: typing.Optional[
        "StrongCustomerAuthenticationModel"
    ] = None
    sub_type: typing.Optional[str] = None
    subnetwork: typing.Optional[str] = None
    to_account: typing.Optional[str] = None
    token: str
    transaction_attributes: typing.Optional[dict[str, typing.Any]] = None
    transaction_metadata: typing.Optional["TransactionMetadata"] = None
    type_: str = pydantic.Field(alias="type")
    user: typing.Optional["CardholderMetadata"] = None
    user_token: typing.Optional[str] = None
    user_transaction_time: typing.Optional[str] = None
    vdcap_qualified: typing.Optional[bool] = None
    velocity_control_balances: typing.Optional[dict[str, typing.Any]] = None
    visa_pop_code: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class TransactionOptions(pydantic.BaseModel):
    additional_data: typing.Optional[str] = None
    card_expiration_date_yymm: typing.Optional[str] = None
    database_transaction_timeout: typing.Optional[int] = None
    encryption_key_id: typing.Optional[str] = None
    is_async: typing.Optional[bool] = None
    pre_auth_time_limit: typing.Optional[str] = None
    send_expiration_date: typing.Optional[bool] = None
    send_track_data: typing.Optional[bool] = None
    transaction_timeout_threshold_seconds: typing.Optional[int] = None
    transaction_token: typing.Optional[str] = None


class Transit(pydantic.BaseModel):
    transaction_type: str
    transportation_mode: str


class TriggeredRule(pydantic.BaseModel):
    alert: bool
    entity_type: str
    rule_name: str
    suppress_alert: bool
    tags: list["Tag"]


class UnloadRequestModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    funding_source_address_token: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    original_order_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class UserAccountsBalanceResponse(pydantic.BaseModel):
    account_balances: list["AccountBalance"]
    user_token: typing.Optional[str] = None


class UserAssociation(pydantic.BaseModel):
    single_inventory_user: typing.Optional[bool] = None
    single_inventory_user_token: typing.Optional[str] = None


class UserCardHolderResponse(pydantic.BaseModel):
    account_holder_group_token: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    authentication: typing.Optional["Authentication"] = None
    birth_date: typing.Optional[str] = None
    birth_place: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    city: typing.Optional[str] = None
    company: typing.Optional[str] = None
    corporate_card_holder: typing.Optional[bool] = None
    country: typing.Optional[str] = None
    created_time: str
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    gender: typing.Optional[str] = None
    honorific: typing.Optional[str] = None
    id_card_expiration_date: typing.Optional[str] = None
    id_card_number: typing.Optional[str] = None
    identifications: typing.Optional[list["IdentificationResponseModel"]] = None
    ip_address: typing.Optional[str] = None
    last_modified_time: str
    last_name: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    parent_token: typing.Optional[str] = None
    passport_expiration_date: typing.Optional[str] = None
    passport_number: typing.Optional[str] = None
    password: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    state: typing.Optional[str] = None
    status: typing.Optional[str] = None
    title: typing.Optional[str] = None
    token: typing.Optional[str] = None
    uses_parent_account: typing.Optional[bool] = None
    zip: typing.Optional[str] = None


class UserCardHolderSearchModel(pydantic.BaseModel):
    dda: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    ssn: typing.Optional[str] = None


class VcnDataModel(pydantic.BaseModel):
    virtual_pan: typing.Optional[str] = None


class VelocityControlBalanceResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: float
    approvals_only: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    available: "Available"
    currency_code: str
    include_cashback: typing.Optional[bool] = None
    include_credits: typing.Optional[bool] = None
    include_purchases: typing.Optional[bool] = None
    include_transfers: typing.Optional[bool] = None
    include_withdrawals: typing.Optional[bool] = None
    merchant_scope: typing.Optional["MerchantScope"] = None
    money_in_transaction: typing.Optional["MoneyInTransaction"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: str


class VelocityControlRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: typing.Optional[float] = None
    approvals_only: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    currency_code: typing.Optional[str] = None
    include_cashback: typing.Optional[bool] = None
    include_credits: typing.Optional[bool] = None
    include_purchases: typing.Optional[bool] = None
    include_transfers: typing.Optional[bool] = None
    include_withdrawals: typing.Optional[bool] = None
    merchant_scope: typing.Optional["MerchantScope"] = None
    money_in_transaction: typing.Optional["MoneyInTransaction"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: typing.Optional[str] = None


class VelocityControlResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: float
    approvals_only: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    currency_code: str
    include_cashback: typing.Optional[bool] = None
    include_credits: typing.Optional[bool] = None
    include_purchases: typing.Optional[bool] = None
    include_transfers: typing.Optional[bool] = None
    include_withdrawals: typing.Optional[bool] = None
    merchant_scope: typing.Optional["MerchantScope"] = None
    money_in_transaction: typing.Optional["MoneyInTransaction"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: str


class VelocityControlUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: typing.Optional[float] = None
    approvals_only: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    currency_code: typing.Optional[str] = None
    include_cashback: typing.Optional[bool] = None
    include_credits: typing.Optional[bool] = None
    include_purchases: typing.Optional[bool] = None
    include_transfers: typing.Optional[bool] = None
    include_withdrawals: typing.Optional[bool] = None
    merchant_scope: typing.Optional["MerchantScope"] = None
    money_in_transaction: typing.Optional["MoneyInTransaction"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: typing.Optional[str] = None


class VisaClickToPayBillingAddress(pydantic.BaseModel):
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    postal_code: typing.Optional[str] = pydantic.Field(default=None, alias="postalCode")
    state: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayCard(pydantic.BaseModel):
    billing_address: typing.Optional['VisaClickToPayBillingAddress'] = pydantic.Field(default=None, alias='billingAddress')
    card_token: typing.Optional[str] = pydantic.Field(default=None, alias='cardToken')
    name_on_card: typing.Optional[str] = pydantic.Field(default=None, alias='nameOnCard')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayConsumerInformation(pydantic.BaseModel):
    country_code: str = pydantic.Field(alias="countryCode")
    emails: list[str]
    external_consumer_i_d: str = pydantic.Field(alias="externalConsumerID")
    first_name: str = pydantic.Field(alias="firstName")
    last_name: str = pydantic.Field(alias="lastName")
    locale: str
    middle_name: str = pydantic.Field(alias="middleName")
    phones: list[str]
    state: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayEnrollCardsRequest(pydantic.BaseModel):
    card: typing.Optional['VisaClickToPayCard'] = None
    user_token: typing.Optional[str] = pydantic.Field(default=None, alias='userToken')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayEnrollRequest(pydantic.BaseModel):
    card: typing.Optional['VisaClickToPayCard'] = None
    user: typing.Optional['VisaClickToPayUser'] = None


class VisaClickToPayGetUserDataResponse(pydantic.BaseModel):
    data: list["VisaClickToPayUserData"]


class VisaClickToPayIntent(pydantic.BaseModel):
    type_: str = pydantic.Field(alias="type")
    value: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayPaymentInstrument(pydantic.BaseModel):
    account_number: str = pydantic.Field(alias="accountNumber")
    billing_address: "VisaClickToPayBillingAddress" = pydantic.Field(
        alias="billingAddress"
    )
    expiration_date: str = pydantic.Field(alias="expirationDate")
    name_on_card: str = pydantic.Field(alias="nameOnCard")
    payment_account_reference: str = pydantic.Field(alias="paymentAccountReference")
    status: str
    token_details: dict[str, typing.Any] = pydantic.Field(alias="tokenDetails")
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayResponse(pydantic.BaseModel):
    request_trace_id: str = pydantic.Field(alias="requestTraceId")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayStatusDetails(pydantic.BaseModel):
    error_details: list[dict[str, typing.Any]] = pydantic.Field(alias="errorDetails")
    intent: "VisaClickToPayIntent"
    status: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayStatusResponse(pydantic.BaseModel):
    consumer_information: typing.Optional[dict[str, typing.Any]] = pydantic.Field(
        default=None, alias="consumerInformation"
    )
    details: typing.Optional[list["VisaClickToPayStatusDetails"]] = None
    status: str

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayUpdateCardRequest(pydantic.BaseModel):
    card: typing.Optional['VisaClickToPayCard'] = None
    user_token: typing.Optional[str] = pydantic.Field(default=None, alias='userToken')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayUpdateCardholderRequest(pydantic.BaseModel):
    user: typing.Optional['VisaClickToPayUser'] = None


class VisaClickToPayUser(pydantic.BaseModel):
    country: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = pydantic.Field(default=None, alias='firstName')
    last_name: typing.Optional[str] = pydantic.Field(default=None, alias='lastName')
    locale: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    user_token: typing.Optional[str] = pydantic.Field(default=None, alias='userToken')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayUserData(pydantic.BaseModel):
    consumer_information: "VisaClickToPayConsumerInformation" = pydantic.Field(
        alias="consumerInformation"
    )
    intent: "VisaClickToPayIntent"
    payment_instruments: list["VisaClickToPayPaymentInstrument"] = pydantic.Field(
        alias="paymentInstruments"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class WalletProviderCardOnFile(pydantic.BaseModel):
    address_verification: typing.Optional['DigitalWalletTokenAddressVerification'] = None
    enabled: typing.Optional[bool] = None


class WalletProviderProfile(pydantic.BaseModel):
    account: "Account"
    device_score: str
    pan_source: str
    reason_code: str
    recommendation_reasons: list[str]
    risk_assessment: "RiskAssessment"


class WebPushProvisioning(pydantic.BaseModel):
    wpp_apple_card_template_id: typing.Optional[str] = None
    wpp_apple_partner_id: typing.Optional[str] = None
    wpp_google_piaid: typing.Optional[str] = None


class WebPushProvisioningApplePayJwsHeader(pydantic.BaseModel):
    kid: str


class WebPushProvisioningApplePayJwsModel(pydantic.BaseModel):
    header: "WebPushProvisioningApplePayJwsHeader"
    payload: str
    protected: str
    signature: str


class WebPushProvisioningApplePayJwtResponse(pydantic.BaseModel):
    jws: "WebPushProvisioningApplePayJwsModel"
    state: str


class Webhook(pydantic.BaseModel):
    endpoint: typing.Optional[str] = None
    password: typing.Optional[str] = None
    secret: typing.Optional[str] = None
    username: typing.Optional[str] = None


class WebhookBaseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional['WebhookConfigRequestModel'] = None
    events: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None


class WebhookConfigRequestModel(pydantic.BaseModel):
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    custom_header: typing.Optional[dict[str, typing.Any]] = None
    secret: typing.Optional[str] = None
    signature_algorithm: typing.Optional[str] = None
    url: typing.Optional[str] = None
    use_mtls: typing.Optional[bool] = None


class WebhookConfigResponseModel(pydantic.BaseModel):
    basic_auth_password: str
    basic_auth_username: str
    custom_header: typing.Optional[dict[str, typing.Any]] = None
    secret: typing.Optional[str] = None
    signature_algorithm: typing.Optional[str] = None
    url: str
    use_mtls: typing.Optional[bool] = None


class WebhookPingModel(pydantic.BaseModel):
    pings: list["EchoPingRequest"]


class WebhookRequestModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional['WebhookConfigRequestModel'] = None
    events: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class WebhookResponseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: "WebhookConfigResponseModel"
    created_time: typing.Optional[str] = None
    events: list[str]
    last_modified_time: typing.Optional[str] = None
    name: str
    token: typing.Optional[str] = None


class WithdrawalRequestModel(pydantic.BaseModel):
    account_type: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    card_acceptor: typing.Optional["CardAcceptorModel"] = None
    card_token: typing.Optional[str] = None
    mid: typing.Optional[str] = None
    pin: typing.Optional[str] = None
    webhook: typing.Optional["Webhook"] = None


class XpayPushTokenizeRequestData(pydantic.BaseModel):
    card_type: str
    display_name: str
    extra_provision_payload: str
    last_digits: str
    network: str
    token_service_provider: str


class CreateCardForAccountApplicationJson(pydantic.BaseModel):
    pass


ListStatementLedgerEntries200Response = list[LedgerEntry]


class DeleteAdditionalAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class CreateAliasHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class GetAliasIdByValue200Response(pydantic.BaseModel):
    id: str


class GetAliasIdByValueApplicationJson(pydantic.BaseModel):
    alias_value: typing.Optional[str] = pydantic.Field(default=None, alias='aliasValue')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class GetAliasIdByValueHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class GetAliasByExternalIdHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


InquireAliasAvailability200Response = list[AdsAliasInquiryResponse]


class InquireAliasAvailabilityHeaders(pydantic.BaseModel):
    participant_id: str = pydantic.Field(serialization_alias="participant-id")
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


ResolveAlias200Response = list[AdsAliasResolveResponse]


class ResolveAliasHeaders(pydantic.BaseModel):
    participant_id: str = pydantic.Field(serialization_alias="participant-id")
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


class GetAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class UpdateAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class DeleteAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class CreateAdditionalAliasesHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class GetCardsByAliasHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class CreateCardByAliasHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class UpdateAliasStatusApplicationJson(pydantic.BaseModel):
    status: typing.Optional[str] = None


class UpdateAliasStatusHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class GetCardByCardTokenHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class UpdatePaymentCredentialHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class DeletePaymentCredentialHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class CreateReport200Response(pydantic.BaseModel):
    report_id: str = pydantic.Field(alias="reportId")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CreateReportHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class GetReportByIdHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


GetFileByReportAndFileId200Response = list[AdsReportFileResponse]


class GetFileByReportAndFileIdHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    participant_id: str = pydantic.Field(serialization_alias="participant-id")


class GetClicktopayMastercardCheckeligibilityHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


class PostClicktopayMastercardEnrollHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


class GetClicktopayMastercardStatusTokenHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


class UpdateCardInfoHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    external_consumer_id_owner_bid: str = pydantic.Field(
        serialization_alias="external-consumer-id-owner-bid"
    )


class DeleteCardInfoHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    external_consumer_id_owner_bid: str = pydantic.Field(
        serialization_alias="external-consumer-id-owner-bid"
    )


class EnrollCardholderHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    external_consumer_id_owner_bid: str = pydantic.Field(
        serialization_alias="external-consumer-id-owner-bid"
    )


class EnrollCardHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    external_consumer_id_owner_bid: str = pydantic.Field(
        serialization_alias="external-consumer-id-owner-bid"
    )


class GetUserDataHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    external_consumer_id_owner_bid: str = pydantic.Field(
        serialization_alias="external-consumer-id-owner-bid"
    )


class GetStatusHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    external_consumer_id_owner_bid: str = pydantic.Field(
        serialization_alias="external-consumer-id-owner-bid"
    )


class UpdateCardHolderInfoHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")
    external_consumer_id_owner_bid: str = pydantic.Field(
        serialization_alias="external-consumer-id-owner-bid"
    )


class DeleteCardHolderInfoHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


class GenerateApplePayWPPJWTHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


class SendOPCDataToGooglePayHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


class GetWPPParametersHeaders(pydantic.BaseModel):
    req_sys_id: str = pydantic.Field(serialization_alias="req-sys-id")


def get_subclasses_from_same_file() -> list[typing.Type[pydantic.BaseModel]]:
    """
    Due to how Python declares classes in a module,
    we need to update_forward_refs for all the schemas generated
    here in the situation where there are nested classes.
    """
    calling_frame = inspect.currentframe()
    if not calling_frame:
        return []
    else:
        calling_frame = calling_frame.f_back
    module = inspect.getmodule(calling_frame)

    subclasses = []
    for _, c in inspect.getmembers(module):
        if (
            inspect.isclass(c)
            and issubclass(c, pydantic.BaseModel)
            and c != pydantic.BaseModel
        ):
            subclasses.append(c)

    return subclasses


subclasses: list[typing.Type[pydantic.BaseModel]] = get_subclasses_from_same_file()
for c in subclasses:
    c.model_rebuild()
