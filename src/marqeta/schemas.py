from __future__ import annotations

import inspect
import typing
import decimal
import enum

import pydantic


class ACHListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['BaseAchResponseModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ATCInformationModel(pydantic.BaseModel):
    atc_discrepancy_indicator: typing.Optional[str] = None
    atc_discrepancy_value: typing.Optional[float] = None
    atc_value: typing.Optional[float] = None


class AcceptedCountriesListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AcceptedCountriesModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AccountAdjustmentPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountAdjustmentResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    account_token: typing.Optional[str] = None
    adjustment_detail_object: typing.Optional[dict[str, typing.Any]] = None
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    detail_token: typing.Optional[str] = None
    external_adjustment_id: typing.Optional[str] = None
    note: typing.Optional[str] = None
    original_ledger_entry_token: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    related_detail_object: typing.Optional[dict[str, typing.Any]] = None
    related_detail_token: typing.Optional[str] = None
    source_account_type: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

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
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    current_end_time: typing.Optional[str] = None
    current_payment_due_date: typing.Optional[str] = None
    current_start_time: typing.Optional[str] = None
    next_end_time: typing.Optional[str] = None
    next_payment_due_date: typing.Optional[str] = None
    next_start_time: typing.Optional[str] = None
    short_code: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class AccountBundleTransitionReq(pydantic.BaseModel):
    new_bundle_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AccountBundleTransitionResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    new_bundle_token: typing.Optional[str] = None
    original_bundle_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transition_state: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class AccountBundleTransitionsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountBundleTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AccountCardsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    billing_cycle_day: typing.Optional[int] = None
    card_level: typing.Optional[str] = None
    e_disclosure_active: typing.Optional[bool] = None
    fees: typing.Optional[list["ConfigFeeScheduleResponse"]] = None
    min_payment: typing.Optional["AccountConfigMinPayment"] = None
    payment_due_day: typing.Optional[int] = None
    payment_due_interval: typing.Optional[int] = None
    payment_holds: typing.Optional['AccountConfigPaymentHolds'] = None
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
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    description: typing.Optional[str] = None
    method: typing.Optional['RefundMethod'] = None
    status: typing.Optional['PaymentStatus'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class AccountDocumentResponse(pydantic.BaseModel):
    accepted_at: typing.Optional[str] = None
    asset_token: typing.Optional[str] = None
    asset_urls: typing.Optional['PolicyDocumentAssetURLs'] = None
    effective_from: typing.Optional[str] = None


class AccountDocumentsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountDocumentResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AccountDocumentsResponse(pydantic.BaseModel):
    account_statement: typing.Optional['AccountDocumentResponse'] = None
    benefits_disclosure: typing.Optional['AccountDocumentResponse'] = None
    card_member_agreement: typing.Optional['AccountDocumentResponse'] = None
    e_disclosure: typing.Optional['AccountDocumentResponse'] = None
    privacy_policy: typing.Optional['AccountDocumentResponse'] = None
    rewards_disclosure: typing.Optional['AccountDocumentResponse'] = None
    summary_of_credit_terms: typing.Optional['AccountDocumentResponse'] = None
    terms_schedule: typing.Optional['AccountDocumentResponse'] = None


class AccountFee(pydantic.BaseModel):
    method: typing.Optional['Method'] = None
    type_: typing.Optional['FeeType'] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountFeePage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountFeeResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AccountFeeReq(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    subtype: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountFeeResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    applied_to_amount: typing.Optional[float] = None
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    journal_tokens: typing.Optional[list[str]] = None
    method: typing.Optional[str] = None
    status: typing.Optional[str] = None
    subtype: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountHolderGroupListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountHolderGroupResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    config: typing.Optional['AccountConfigResponse'] = None
    created_time: typing.Optional[str] = None
    credit_limit: typing.Optional[float] = None
    credit_product_token: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    current_balance: typing.Optional[float] = None
    description: typing.Optional[str] = None
    external_offer_id: typing.Optional[str] = None
    latest_statement_cycle_type: typing.Optional["CycleType"] = None
    max_apr_schedules: typing.Optional[list["MaxAPRSchedulesResponse"]] = None
    name: typing.Optional[str] = None
    remaining_min_payment_due: typing.Optional[float] = None
    remaining_statement_balance: typing.Optional[float] = None
    secured_account_token: typing.Optional[str] = None
    status: typing.Optional['AccountStatusEnum'] = None
    substatuses: typing.Optional[list[str]] = None
    token: typing.Optional[str] = None
    type_: typing.Optional['AccountType'] = pydantic.Field(default=None, alias='type')
    updated_time: typing.Optional[str] = None
    usages: typing.Optional[list["AccountUsageResponse"]] = None
    user_substatuses: typing.Optional[list[str]] = None
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountReward(pydantic.BaseModel):
    method: typing.Optional['Method'] = None
    type_: typing.Optional['RewardType'] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountSignupBonusProgressResponse(pydantic.BaseModel):
    accrual_start_time: typing.Optional[str] = None
    maturity_time: typing.Optional[str] = None
    retrieval_time: typing.Optional[str] = None
    target_spend: typing.Optional[float] = None
    total_spend: typing.Optional[float] = None


class AccountStatusEnum(str, enum.Enum):
    UNACTIVATED = "UNACTIVATED"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"
    TERMINATED = "TERMINATED"
    CHARGE_OFF = "CHARGE_OFF"


class AccountTransactionPageResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountTransactionResponse']] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AccountTransactionResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    impact_time: typing.Optional[str] = None
    merchant: typing.Optional[dict[str, typing.Any]] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountTransitionReq(pydantic.BaseModel):
    status: typing.Optional['AccountStatusEnum'] = None
    token: typing.Optional[str] = None


class AccountTransitionResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    original_status: typing.Optional['AccountStatusEnum'] = None
    status: typing.Optional['AccountStatusEnum'] = None
    token: typing.Optional[str] = None


class AccountTransitionsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    aprs: typing.Optional[list['AprScheduleResponse']] = None
    fees: typing.Optional[list["AccountFee"]] = None
    type_: typing.Optional['BalanceType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountUsageUpdateReq(pydantic.BaseModel):
    aprs: typing.Optional[list["AprScheduleUpdateReq"]] = None
    type_: typing.Optional['BalanceType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountUserResponse(pydantic.BaseModel):
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    credit_accounts: typing.Optional[list[dict[str, typing.Any]]] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class AccountsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AccountResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AddressRequestModel(pydantic.BaseModel):
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class AddressResponseModel(pydantic.BaseModel):
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class AndroidPushTokenRequestAddress(pydantic.BaseModel):
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class Application(pydantic.BaseModel):
    access_code: typing.Optional[str] = None
    assets_url: typing.Optional[str] = None
    client_api_base_url: typing.Optional[str] = None
    environment: typing.Optional[str] = None
    program: typing.Optional[str] = None
    program_short_code: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AprScheduleEntryResponse(pydantic.BaseModel):
    apply_next_cycle: typing.Optional[bool] = None
    effective_date: typing.Optional[str] = None
    margin: typing.Optional[float] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")
    value: typing.Optional[float] = None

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
    schedule: typing.Optional[list['AprScheduleEntryResponse']] = None
    type_: typing.Optional['AccountAprType'] = pydantic.Field(default=None, alias='type')
    updated_date: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AprScheduleUpdateReq(pydantic.BaseModel):
    schedule: typing.Optional[list['AprScheduleEntryUpdateReq']] = None
    type_: typing.Optional['AccountAprType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class Association(pydantic.BaseModel):
    card_group_token: typing.Optional[str] = None


class AuthControlExemptMidsListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AuthControlExemptMidsResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AuthControlListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AuthControlResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class AuthControls(pydantic.BaseModel):
    hold_expiration_days: typing.Optional[int] = None
    hold_increase: typing.Optional['HoldIncrease'] = None


class Authentication(pydantic.BaseModel):
    email_verified: typing.Optional[bool] = None
    email_verified_time: typing.Optional[str] = None
    last_password_update_channel: typing.Optional[str] = None
    last_password_update_time: typing.Optional[str] = None


class AutoReloadListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['AutoReloadResponseModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class BadRequestError(pydantic.BaseModel):
    error_code: typing.Optional[str] = None
    error_message: typing.Optional[str] = None


class BalanceType(str, enum.Enum):
    PURCHASE = "PURCHASE"


class BankTransferListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['BankTransferResponseModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class BankTransferTransitionListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['BankTransferTransitionResponseModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class BillPayResponse(pydantic.BaseModel):
    amount: typing.Optional[str] = None
    biller_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    delivery_date: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    payment_token: typing.Optional[str] = None
    payment_type: typing.Optional[str] = None
    processing_date: typing.Optional[str] = None
    status: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['BulkIssuanceResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    apr_policy_detail: typing.Optional['PolicyAprResponse'] = None
    apr_policy_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    credit_product_policy_detail: typing.Optional['PolicyProductResponse'] = None
    credit_product_policy_token: typing.Optional[str] = None
    description: typing.Optional[str] = None
    document_policy_detail: typing.Optional['PolicyDocumentResponse'] = None
    document_policy_token: typing.Optional[str] = None
    fee_policy_detail: typing.Optional['PolicyFeeResponse'] = None
    fee_policy_token: typing.Optional[str] = None
    name: typing.Optional[str] = None
    offer_policy_detail: typing.Optional['PolicyOfferResponse'] = None
    offer_policy_token: typing.Optional[str] = None
    reward_policy_detail: typing.Optional['PolicyRewardResponse'] = None
    reward_policy_token: typing.Optional[str] = None
    status: typing.Optional['BundleResourceStatus'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class BundleResponsePage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['BundleResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class BundleTransitionReq(pydantic.BaseModel):
    status: typing.Optional['BundleResourceStatus'] = None


class BundleTransitionResponse(pydantic.BaseModel):
    bundle_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    original_status: typing.Optional['BundleResourceStatus'] = None
    status: typing.Optional['BundleResourceStatus'] = None
    token: typing.Optional[str] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['BusinessCardHolderResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class BusinessTransitionListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['BusinessTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    created_timestamp: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None


class BusinessUserCardHolderListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['UserCardHolderResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CalculatedBalanceResponse(pydantic.BaseModel):
    available_credit: typing.Optional[float] = None
    current_balance: typing.Optional[float] = None


class CardFulfillmentRequest(pydantic.BaseModel):
    card_fulfillment_reason: typing.Optional[str] = None
    card_personalization: typing.Optional['CardPersonalization'] = None
    shipping: typing.Optional["Shipping"] = None


class CardFulfillmentResponse(pydantic.BaseModel):
    card_fulfillment_reason: typing.Optional[str] = None
    card_personalization: typing.Optional['CardPersonalization'] = None
    shipping: typing.Optional["ShippingInformationResponse"] = None


class CardGroup(pydantic.BaseModel):
    card_tokens: typing.Optional[list[str]] = None
    created_time: typing.Optional[str] = None
    last_issued_card_token: typing.Optional[str] = None
    source_card_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class CardGroupPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardGroup']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CardGroupReq(pydantic.BaseModel):
    card_token: typing.Optional[str] = None


class CardHolderNoteListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardholderNoteResponseModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CardListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CardProductListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardProductResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CardResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class CardTransitionListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CardholderAddressListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardholderAddressResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CardholderAddressResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address_1: typing.Optional[str] = None
    address_2: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    is_default_address: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class CashloadsResponseModel(pydantic.BaseModel):
    vendor_product_id: typing.Optional[str] = None


class ChargebackListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['ChargebackResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ChargebackTransitionListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['ChargebackTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['CommandoModeResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class CommandoModeTransitionListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CommandoModeTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ConfigFeeScheduleEntry(pydantic.BaseModel):
    effective_date: typing.Optional[str] = None
    method: typing.Optional['FeeMethod'] = None
    value: typing.Optional[float] = None


class ConfigFeeScheduleReq(pydantic.BaseModel):
    schedule: typing.Optional[list['ConfigFeeScheduleEntry']] = None
    type_: typing.Optional['AccountProductFeeType'] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ConfigFeeScheduleResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_date: typing.Optional[str] = None
    schedule: typing.Optional[list['ConfigFeeScheduleEntry']] = None
    type_: typing.Optional['AccountProductFeeType'] = pydantic.Field(default=None, alias='type')
    updated_date: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CurrencyBalance(pydantic.BaseModel):
    available_balance: typing.Optional[float] = None
    cached_balance: typing.Optional[float] = None
    credit_balance: typing.Optional[float] = None
    impacted_amount: typing.Optional[float] = None
    ledger_balance: typing.Optional[float] = None
    pending_credits: typing.Optional[float] = None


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
    bucket_number: typing.Optional[int] = None
    current_due: typing.Optional[float] = None
    days_past_due: typing.Optional[int] = None
    past_due_carried_forward: typing.Optional[float] = None
    payment_due_date: typing.Optional[str] = None
    total_due: typing.Optional[float] = None


class DelinquencyStateResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    buckets: typing.Optional[list["DelinquencyBucketResponse"]] = None
    current_due: typing.Optional[float] = None
    date_account_current: typing.Optional[str] = None
    date_account_delinquent: typing.Optional[str] = None
    delinquent_days_past_statement_end_date: typing.Optional[int] = None
    is_delinquent: typing.Optional[bool] = None
    total_days_past_due: typing.Optional[int] = None
    total_due: typing.Optional[float] = None
    total_past_due: typing.Optional[float] = None


class DelinquencyStatus(str, enum.Enum):
    CURRENT = "CURRENT"
    DELINQUENT = "DELINQUENT"


class DelinquencyTransitionResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    bucket_count: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    current_due: typing.Optional[float] = None
    impact_time: typing.Optional[str] = None
    is_rolled_back: typing.Optional[bool] = None
    oldest_payment_due_date: typing.Optional[str] = None
    original_status: typing.Optional['DelinquencyStatus'] = None
    status: typing.Optional['DelinquencyStatus'] = None
    token: typing.Optional[str] = None
    total_due: typing.Optional[float] = None
    total_past_due: typing.Optional[float] = None
    transition_trigger_reason: typing.Optional['DelinquencyTransitionTriggerReason'] = None
    transition_trigger_time: typing.Optional[str] = None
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
    count: typing.Optional[int] = None
    data: typing.Optional[list['DelinquencyTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class DepositAccountResponse(pydantic.BaseModel):
    account_number: typing.Optional[str] = None
    allow_immediate_credit: typing.Optional[bool] = None
    business_token: typing.Optional[str] = None
    routing_number: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class DepositAccountUpdateRequest(pydantic.BaseModel):
    allow_immediate_credit: typing.Optional[bool] = None


class DepositDepositResponse(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    business_token: typing.Optional[str] = None
    company_discretionary_data: typing.Optional[str] = None
    company_entry_description: typing.Optional[str] = None
    company_identification: typing.Optional[str] = None
    company_name: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    direct_deposit_account_token: typing.Optional[str] = None
    individual_identification_number: typing.Optional[str] = None
    individual_name: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    settlement_date: typing.Optional[str] = None
    standard_entry_class_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    state_reason: typing.Optional[str] = None
    state_reason_code: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DigitalWalletTokenListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['DigitalWalletToken']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class DigitalWalletTokenTransitionListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['DigitalWalletTokenTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class DigitalWalletTokenization(pydantic.BaseModel):
    card_art_id: typing.Optional[str] = None
    provisioning_controls: typing.Optional['ProvisioningControls'] = None


class DirectDepositAccountListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['DirectDepositAccountResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['DepositDepositResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['DirectDepositTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    direct_deposit_account_token: typing.Optional[str] = None
    direct_deposit_token: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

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
    case_management_identifier: typing.Optional[str] = None
    reason: typing.Optional[str] = None


class DisputeResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    category: typing.Optional['DisputeCategory'] = None
    created_time: typing.Optional[str] = None
    ledger_entry_token: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    resolved_at: typing.Optional[str] = None
    status: typing.Optional['DisputeStatus'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class DisputeResponsePage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['DisputeResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    status: typing.Optional['DisputeStatus'] = None
    token: typing.Optional[str] = None


class Error(pydantic.BaseModel):
    code: typing.Optional[int] = None
    message: typing.Optional[str] = None


class ExpirationOffset(pydantic.BaseModel):
    min_offset: typing.Optional['MinOffset'] = None
    unit: typing.Optional[str] = None
    value: typing.Optional[int] = None


class FeeListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['FeeResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    account_token: typing.Optional[str] = None
    available_credit_adjustment: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    current_balance_adjustment: typing.Optional[float] = None
    expected_available_credit: typing.Optional[float] = None
    expected_current_balance: typing.Optional[float] = None
    final_available_credit: typing.Optional[float] = None
    final_current_balance: typing.Optional[float] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class ForbiddenError(pydantic.BaseModel):
    error_code: typing.Optional[str] = None
    error_message: typing.Optional[str] = None


class FraudFeedbackRequest(pydantic.BaseModel):
    actor: typing.Optional[str] = None
    amount: typing.Optional[str] = None
    is_fraud: typing.Optional[bool] = None
    status: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


class FraudFeedbackResponse(pydantic.BaseModel):
    message: typing.Optional[str] = None


class FulfillmentAddressResponse(pydantic.BaseModel):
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


class FulfillmentRequest(pydantic.BaseModel):
    card_personalization: typing.Optional['CardPersonalization'] = None
    shipping: typing.Optional["Shipping"] = None


class FulfillmentResponse(pydantic.BaseModel):
    card_personalization: typing.Optional['CardPersonalization'] = None
    shipping: typing.Optional["ShippingInformationResponse"] = None


class FundingAccountListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['FundingAccountResponseModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class GPAUnloadListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['GpaReturns']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class IdentificationRequestModel(pydantic.BaseModel):
    expiration_date: typing.Optional[str] = None
    issuing_country: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class IdentificationResponseModel(pydantic.BaseModel):
    expiration_date: typing.Optional[str] = None
    issuing_country: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[str] = None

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
    error_code: typing.Optional[str] = None
    error_message: typing.Optional[str] = None


class JournalEntriesPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['JournalEntry']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class JournalEntry(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    detail_object: typing.Optional[dict[str, typing.Any]] = None
    detail_token: typing.Optional[str] = None
    group: typing.Optional[str] = None
    id: typing.Optional[str] = None
    impact_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    original_currency: typing.Optional["OriginalCurrency"] = None
    program_migration_time: typing.Optional[str] = None
    related_token: typing.Optional[str] = None
    request_time: typing.Optional[str] = None
    root_token: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class KYCListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['KycResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class LedgerEntriesPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['LedgerEntry']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class LedgerEntry(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    detail_object: typing.Optional[dict[str, typing.Any]] = None
    detail_token: typing.Optional[str] = None
    group: typing.Optional[str] = None
    id: typing.Optional[str] = None
    impact_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    original_currency: typing.Optional["OriginalCurrency"] = None
    related_token: typing.Optional[str] = None
    request_time: typing.Optional[str] = None
    root_token: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class LinkedAccountBalanceResponse(pydantic.BaseModel):
    account_balance: typing.Optional[float] = None
    available_balance: typing.Optional[float] = None
    balance_iso_currency_code: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    processor_token: typing.Optional[str] = None


class MCCConfig(pydantic.BaseModel):
    authorization_controls: typing.Optional['AuthControls'] = None


class MCCGroupListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['MccGroupModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class MaxAPRSchedulesResponse(pydantic.BaseModel):
    end_date: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    start_date: typing.Optional[str] = None
    value: typing.Optional[float] = None


class MerchantGroupListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['MerchantGroupResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    success: typing.Optional[bool] = None


class MinOffset(pydantic.BaseModel):
    unit: typing.Optional[str] = None
    value: typing.Optional[int] = None


class OrderScope(pydantic.BaseModel):
    gpa: typing.Optional['Gpa'] = None
    msa: typing.Optional['Msa'] = None


class OriginalCurrency(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    code: typing.Optional[str] = None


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
    amount: typing.Optional[float] = None
    bucket: typing.Optional[str] = None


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
    account_token: typing.Optional[str] = None
    allocations: typing.Optional[list["PaymentAllocationResponse"]] = None
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    hold_days: typing.Optional[int] = None
    hold_end_time: typing.Optional[str] = None
    is_manually_released: typing.Optional[bool] = None
    metadata: typing.Optional[str] = None
    method: typing.Optional[str] = None
    on_hold: typing.Optional[bool] = None
    payment_schedule_token: typing.Optional[str] = None
    payment_source_token: typing.Optional[str] = None
    program_migration_time: typing.Optional[str] = None
    refund_details: typing.Optional["RefundDetailsResponse"] = None
    returned_details: typing.Optional["ReturnedDetails"] = None
    status: typing.Optional['PaymentStatus'] = None
    token: typing.Optional[str] = None
    transitions: typing.Optional[list['PaymentTransitionResponse']] = None
    updated_time: typing.Optional[str] = None
    waive_returned_payment_fee: typing.Optional[bool] = None


class PaymentReminderPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PaymentReminderResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PaymentReminderResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    days_until_due: typing.Optional[int] = None
    payment_cutoff_date: typing.Optional[str] = None
    payment_due_date: typing.Optional[str] = None
    remaining_minimum_payment_due: typing.Optional[float] = None
    statement_summary_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['PaymentScheduleResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PaymentScheduleResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    amount_category: typing.Optional['PaymentScheduleAmountCategory'] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    frequency: typing.Optional['PaymentScheduleFrequency'] = None
    next_payment_impact_date: typing.Optional[str] = None
    payment_day: typing.Optional[str] = None
    payment_source_token: typing.Optional[str] = None
    status: typing.Optional['PaymentScheduleStatus'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class PaymentScheduleStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    TERMINATED = "TERMINATED"


class PaymentScheduleTransitionCreateReq(pydantic.BaseModel):
    status: typing.Optional['PaymentScheduleStatus'] = None
    token: typing.Optional[str] = None


class PaymentScheduleTransitionPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PaymentScheduleTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PaymentScheduleTransitionResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    payment_schedule_token: typing.Optional[str] = None
    status: typing.Optional['PaymentScheduleStatus'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['PaymentSourceResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PaymentSourceResponse(pydantic.BaseModel):
    account_suffix: typing.Optional[str] = None
    account_token: typing.Optional[str] = None
    bank_name: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    name: typing.Optional[str] = None
    owner: typing.Optional[str] = None
    routing_number: typing.Optional[str] = None
    source_type: typing.Optional[str] = None
    status: typing.Optional['PaymentSourceStatusEnum'] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    verification_notes: typing.Optional[str] = None
    verification_status: typing.Optional[str] = None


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
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    payment_token: typing.Optional[str] = None
    status: typing.Optional['PaymentStatus'] = None
    token: typing.Optional[str] = None


class PaymentsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PaymentDetailResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PeriodicFeeSchedule(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    effective_date: typing.Optional[str] = None
    next_fee_impact_date: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class PeriodicFeeSchedulePage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PeriodicFeeSchedule']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PoliciesDocumentPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PolicyDocumentResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PoliciesProductPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PolicyProductResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    external_token: typing.Optional[str] = None
    name: typing.Optional[str] = None
    tiers: typing.Optional[list['PolicyAprTierResponse']] = None


class PolicyAprResponse(pydantic.BaseModel):
    created_time: typing.Optional[str] = None
    description: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    name: typing.Optional[str] = None
    purchases: typing.Optional['PolicyAprPurchaseResponse'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class PolicyAprTierReq(pydantic.BaseModel):
    margin_rate: typing.Optional[float] = None


class PolicyAprTierResponse(pydantic.BaseModel):
    apr: typing.Optional[float] = None
    margin_rate: typing.Optional[float] = None


class PolicyAprUpdateReq(pydantic.BaseModel):
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    purchases: typing.Optional["PolicyAprPurchaseReq"] = None
    token: typing.Optional[str] = None


class PolicyAprsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PolicyAprResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PolicyDocumentAssetAndTemplateReq(pydantic.BaseModel):
    asset_token: typing.Optional[str] = None
    template_token: typing.Optional[str] = None


class PolicyDocumentAssetAndTemplateResponse(pydantic.BaseModel):
    asset_created_time: typing.Optional[str] = None
    asset_token: typing.Optional[str] = None
    asset_urls: typing.Optional['PolicyDocumentAssetURLs'] = None
    template_created_time: typing.Optional[str] = None
    template_token: typing.Optional[str] = None
    template_urls: typing.Optional['PolicyDocumentTemplateURLs'] = None


class PolicyDocumentAssetReq(pydantic.BaseModel):
    asset_token: typing.Optional[str] = None


class PolicyDocumentAssetResponse(pydantic.BaseModel):
    asset_created_time: typing.Optional[str] = None
    asset_token: typing.Optional[str] = None
    asset_urls: typing.Optional['PolicyDocumentAssetURLs'] = None


class PolicyDocumentAssetURLs(pydantic.BaseModel):
    html: typing.Optional[str] = None
    pdf: typing.Optional[str] = None
    png: typing.Optional[str] = None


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
    account_statement: typing.Optional['PolicyDocumentTemplateResponse'] = None
    benefits_disclosure_premium: typing.Optional['PolicyDocumentAssetResponse'] = None
    benefits_disclosure_traditional: typing.Optional['PolicyDocumentAssetResponse'] = None
    card_member_agreement: typing.Optional['PolicyDocumentAssetResponse'] = None
    created_time: typing.Optional[str] = None
    e_disclosure: typing.Optional['PolicyDocumentAssetResponse'] = None
    name: typing.Optional[str] = None
    noaa_multiple_reason_with_dodd_frank: typing.Optional['PolicyDocumentTemplateResponse'] = None
    noaa_single_reason: typing.Optional['PolicyDocumentTemplateResponse'] = None
    noaa_single_reason_with_dodd_frank: typing.Optional['PolicyDocumentTemplateResponse'] = None
    pre_qualification_disclosure: typing.Optional['PolicyDocumentAssetAndTemplateResponse'] = None
    privacy_policy: typing.Optional['PolicyDocumentAssetResponse'] = None
    rewards_disclosure: typing.Optional['PolicyDocumentAssetAndTemplateResponse'] = None
    summary_of_credit_terms: typing.Optional['PolicyDocumentAssetAndTemplateResponse'] = None
    terms_schedule: typing.Optional['PolicyDocumentTemplateResponse'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class PolicyDocumentTemplateReq(pydantic.BaseModel):
    template_token: typing.Optional[str] = None


class PolicyDocumentTemplateResponse(pydantic.BaseModel):
    template_created_time: typing.Optional[str] = None
    template_token: typing.Optional[str] = None
    template_urls: typing.Optional['PolicyDocumentTemplateURLs'] = None


class PolicyDocumentTemplateURLs(pydantic.BaseModel):
    html: typing.Optional[str] = None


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
    account: typing.Optional['PolicyFeeAccount'] = None
    created_time: typing.Optional[str] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class PolicyFeeUpdateReq(pydantic.BaseModel):
    account: typing.Optional["PolicyFeeAccount"] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    periodic: typing.Optional["PolicyFeePeriodic"] = None


class PolicyFeesPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PolicyFeeResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PolicyOfferResponse(pydantic.BaseModel):
    created_time: typing.Optional[str] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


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
    level: typing.Optional['PolicyProductCardProductLevel'] = None
    network: typing.Optional[str] = None
    token: typing.Optional[str] = None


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
    card_products: typing.Optional[list['PolicyProductCardProductResponse']] = None
    classification: typing.Optional['ProductClassification'] = None
    created_time: typing.Optional[str] = None
    credit_line: typing.Optional['ProductCreditLine'] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    interest_calculation: typing.Optional['InterestCalculation'] = None
    name: typing.Optional[str] = None
    payments: typing.Optional['PolicyProductPaymentConfiguration'] = None
    product_sub_type: typing.Optional['ProductSubType'] = None
    product_type: typing.Optional['ProductType'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None
    usage: typing.Optional[list['BalanceType']] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['PolicyRewardResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    accrual_strategy: typing.Optional['PolicyRewardAccrualType'] = None
    conversions: typing.Optional[list['PolicyRewardConversion']] = None
    created_time: typing.Optional[str] = None
    description: typing.Optional[str] = None
    exclusions: typing.Optional['PolicyRewardExclusions'] = None
    name: typing.Optional[str] = None
    redemption_strategy: typing.Optional['PolicyRewardRedemptionStrategy'] = None
    rounding_strategy: typing.Optional['PolicyRewardRoundingStrategy'] = None
    rules: typing.Optional[list['PolicyRewardPlatformRule']] = None
    settlement_strategy: typing.Optional['PolicyRewardSettlementType'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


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
    message: typing.Optional[str] = None
    status: typing.Optional[str] = None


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
    card_product_tokens: typing.Optional[list[str]] = None
    classification: typing.Optional['ProductClassification'] = None
    config: typing.Optional['ProductConfig'] = None
    created_time: typing.Optional[str] = None
    credit_line: typing.Optional['ProductCreditLine'] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    interest_calculation: typing.Optional['InterestCalculation'] = None
    min_payment_calculation: typing.Optional['ProductMinPaymentCalculation'] = None
    min_payment_flat_amount: typing.Optional[float] = None
    min_payment_percentage: typing.Optional[float] = None
    name: typing.Optional[str] = None
    parent_product_token: typing.Optional[str] = None
    payment_allocation_order: typing.Optional[list['PaymentAllocationOrderEnum']] = None
    product_sub_type: typing.Optional['ProductSubType'] = None
    product_type: typing.Optional['ProductType'] = None
    status: typing.Optional['ResourceStatus'] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None
    usage: typing.Optional[list['BalanceType']] = None


class ProductSubType(str, enum.Enum):
    CREDIT_CARD = "CREDIT_CARD"
    SECURED_CARD = "SECURED_CARD"


class ProductType(str, enum.Enum):
    REVOLVING = "REVOLVING"


class ProductsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['ProductResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ProgramFundingPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['ProgramFundingResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ProgramFundingResponse(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    memo: typing.Optional[str] = None
    post_time: typing.Optional[str] = None
    short_code: typing.Optional[str] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['ProgramGatewayResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ProgramGatewayResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    custom_header: typing.Optional['ProgramGatewayCustomHeaderResponse'] = None
    mtls: typing.Optional[bool] = None
    name: typing.Optional[str] = None
    timeout_millis: typing.Optional[int] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None
    url: typing.Optional[str] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['ProgramReserveTransactionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ProgramTransferListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['ProgramTransferResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class ProgramTransferTypeListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['ProgramTransferTypeResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PushToCardDisburseListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PushToCardDisbursementResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class PushToCardListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['PushToCardResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class RealTimeFeeGroupListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['RealTimeFeeGroup']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    description: typing.Optional[str] = None
    method: typing.Optional['RefundMethod'] = None
    status: typing.Optional['RefundStatus'] = None


class RefundMethod(str, enum.Enum):
    ACH = "ACH"
    CHECK = "CHECK"


class RefundResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    method: typing.Optional['RefundMethod'] = None
    payment_source_token: typing.Optional[str] = None
    status: typing.Optional['RefundStatus'] = None
    token: typing.Optional[str] = None
    type_: typing.Optional['RefundType'] = pydantic.Field(default=None, alias='type')
    updated_time: typing.Optional[str] = None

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
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    refund_token: typing.Optional[str] = None
    status: typing.Optional['RefundStatus'] = None
    token: typing.Optional[str] = None


class RefundTransitionsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['RefundTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class RefundType(str, enum.Enum):
    PAYMENT_REFUND = "PAYMENT_REFUND"
    CREDIT_BALANCE_REFUND = "CREDIT_BALANCE_REFUND"


class RefundsPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['RefundResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    return_code: typing.Optional[str] = None
    return_reason: typing.Optional[str] = None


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
    amount: typing.Optional[float] = None
    applied_to_amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional['CurrencyCode'] = None
    description: typing.Optional[str] = None
    method: typing.Optional["Method"] = None
    note: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional['RewardType'] = pydantic.Field(default=None, alias='type')
    updated_time: typing.Optional[str] = None
    value: typing.Optional[float] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class RewardType(str, enum.Enum):
    AUTO_CASH_BACK = "AUTO_CASH_BACK"
    CASH_BACK = "CASH_BACK"
    STATEMENT_CREDIT = "STATEMENT_CREDIT"


class ShippingInformationResponse(pydantic.BaseModel):
    care_of_line: typing.Optional[str] = None
    method: typing.Optional[str] = None
    recipient_address: typing.Optional['FulfillmentAddressResponse'] = None
    return_address: typing.Optional['FulfillmentAddressResponse'] = None


class SimulateRefundTransitionRequest(pydantic.BaseModel):
    status: typing.Optional['RefundStatus'] = None
    token: typing.Optional[str] = None


class Special(pydantic.BaseModel):
    merchant_on_boarding: typing.Optional[bool] = None


class StatementFile(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    closing_date: typing.Optional[str] = None
    opening_date: typing.Optional[str] = None
    signed_url: typing.Optional[str] = None
    statement_summary_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class StatementFilePage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['StatementFile']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class StatementInterestCharge(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    apr_type: typing.Optional[str] = None
    apr_value: typing.Optional[float] = None
    balance_subject_to_interest_rate: typing.Optional[float] = None
    balance_type: typing.Optional[str] = None


class StatementInterestChargesPage(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    data: typing.Optional[list['StatementInterestCharge']] = None
    statement_summary_token: typing.Optional[str] = None


class StatementPaymentInfo(pydantic.BaseModel):
    created_time: typing.Optional[str] = None
    minimum_payment_due: typing.Optional[float] = None
    new_statement_balance: typing.Optional[float] = None
    payment_cutoff_date: typing.Optional[str] = None
    payment_due_date: typing.Optional[str] = None
    statement_summary_token: typing.Optional[str] = None
    three_year_savings: typing.Optional[float] = None
    token: typing.Optional[str] = None
    warnings: typing.Optional[list['StatementPaymentWarning']] = None


class StatementPaymentWarning(pydantic.BaseModel):
    disclosure: typing.Optional[str] = None
    interest_paid: typing.Optional[float] = None
    monthly_payment: typing.Optional[float] = None
    pay_off_period: typing.Optional[int] = None
    period_type: typing.Optional[str] = None
    total_paid: typing.Optional[float] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class StatementReward(pydantic.BaseModel):
    created_time: typing.Optional[str] = None
    current_billing_cycle_reward: typing.Optional[float] = None
    previous_billing_cycle_reward: typing.Optional[float] = None
    token: typing.Optional[str] = None


class StatementSummary(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    available_credit: typing.Optional[float] = None
    closing_balance: typing.Optional[float] = None
    closing_date: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    credit_limit: typing.Optional[float] = None
    credits: typing.Optional[float] = None
    cycle_type: typing.Optional['CycleType'] = None
    days_in_billing_cycle: typing.Optional[int] = None
    fees: typing.Optional[float] = None
    interest: typing.Optional[float] = None
    min_payment_due: typing.Optional[float] = None
    opening_balance: typing.Optional[float] = None
    opening_date: typing.Optional[str] = None
    past_due_amount: typing.Optional[float] = None
    payment_due_date: typing.Optional[str] = None
    payments: typing.Optional[float] = None
    program_migration_time: typing.Optional[str] = None
    purchases: typing.Optional[float] = None
    remaining_min_payment_due: typing.Optional[float] = None
    remaining_statement_balance: typing.Optional[float] = None
    sda_closing_balance: typing.Optional[float] = None
    sda_opening_balance: typing.Optional[float] = None
    token: typing.Optional[str] = None


class StatementSummaryPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['StatementSummary']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class StopOrderListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['StopOrderResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class StrongCustomerAuthenticationModel(pydantic.BaseModel):
    acquirer_exemption: typing.Optional[str] = None
    issuer_exemption: typing.Optional[str] = None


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
    channel: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[str] = None


class SubstatusPage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['SubstatusResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class SubstatusResponse(pydantic.BaseModel):
    attributes: typing.Optional[list[dict[str, typing.Any]]] = None
    created_time: typing.Optional[str] = None
    events: typing.Optional[list["SubstatusEventResponseDetails"]] = None
    is_active: typing.Optional[bool] = None
    resource_token: typing.Optional[str] = None
    resource_type: typing.Optional[str] = None
    state: typing.Optional[str] = None
    substatus: typing.Optional[str] = None
    token: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None


class SubstatusUpdateReq(pydantic.BaseModel):
    channel: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[str] = None


class Success(pydantic.BaseModel):
    success: typing.Optional[bool] = None


class SyncStatementAssetReq(pydantic.BaseModel):
    asset_token: typing.Optional[str] = None
    short_code: typing.Optional[str] = None


class TransactionModelListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['TransactionModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class UnauthorizedError(pydantic.BaseModel):
    error_code: typing.Optional[str] = None
    error_message: typing.Optional[str] = None


class UserCardHolderListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['CardHolderModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    count: typing.Optional[int] = None
    data: typing.Optional[list['UserTransitionResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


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
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    created_timestamp: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class UserValidationRequest(pydantic.BaseModel):
    birth_date: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    random_name_line1_postfix: typing.Optional[str] = None
    ssn: typing.Optional[str] = None


class UserValidationResponse(pydantic.BaseModel):
    birth_date: typing.Optional[bool] = None
    phone: typing.Optional[bool] = None
    random_name_line1_postfix: typing.Optional[bool] = None
    ssn: typing.Optional[bool] = None


class ValidationsRequest(pydantic.BaseModel):
    user: typing.Optional['UserValidationRequest'] = None


class ValidationsResponse(pydantic.BaseModel):
    user: typing.Optional['UserValidationResponse'] = None


class VelocityControlBalance(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: typing.Optional[float] = None
    association: typing.Optional["Association"] = None
    currency_code: typing.Optional[str] = None
    merchant_scope: typing.Optional["MerchantScope"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: typing.Optional["VelocityWindow"] = None
    velocity_window_start_day: typing.Optional[int] = None
    available: typing.Optional[dict[str, typing.Any]] = None


class VelocityControlBalanceListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['VelocityControlBalanceResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class VelocityControlBalancePage(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['VelocityControlBalance']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class VelocityControlListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['VelocityControlResponse']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class VelocityControlResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    amount_limit: typing.Optional[float] = None
    association: typing.Optional["Association"] = None
    currency_code: typing.Optional[str] = None
    merchant_scope: typing.Optional["MerchantScope"] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    usage_limit: typing.Optional[int] = None
    velocity_window: typing.Optional["VelocityWindow"] = None
    velocity_window_start_day: typing.Optional[int] = None


class VelocityWindow(str, enum.Enum):
    MONTH = "MONTH"


class WebhookEventResendContainerResponse(pydantic.BaseModel):
    unused: typing.Optional[str] = None


class WebhookResponseModelListResponse(pydantic.BaseModel):
    count: typing.Optional[int] = None
    data: typing.Optional[list['WebhookResponseModel']] = None
    end_index: typing.Optional[int] = None
    is_more: typing.Optional[bool] = None
    start_index: typing.Optional[int] = None


class WebhookUpdateCustomHeaderRequest(pydantic.BaseModel):
    custom_header: typing.Optional[dict[str, typing.Any]] = None


class YearToDate(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    statement_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    total_fees: typing.Optional[float] = None
    total_interest: typing.Optional[float] = None


class AcceptedCountriesModel(pydantic.BaseModel):
    country_codes: typing.Optional[list[str]] = None
    created_time: typing.Optional[str] = None
    is_whitelist: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AccessTokenResponse(pydantic.BaseModel):
    accesstoken_id: typing.Optional[str] = None
    application: typing.Optional["Application"] = None
    expires: typing.Optional[str] = None
    master_roles: typing.Optional[list[str]] = None
    one_time: typing.Optional[bool] = None
    token: typing.Optional[str] = None
    token_type: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class Account(pydantic.BaseModel):
    email_address: typing.Optional[str] = None
    id: typing.Optional[str] = None
    score: typing.Optional[str] = None


class AccountBalance(pydantic.BaseModel):
    balances: typing.Optional[dict[str, typing.Any]] = None
    default_currency_code: typing.Optional[str] = None
    description: typing.Optional[str] = None
    impacted_amount: typing.Optional[float] = None
    last_updated_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AccountBalanceResponse(pydantic.BaseModel):
    account_balance: typing.Optional['AccountBalance'] = None


class AccountFunding(pydantic.BaseModel):
    entry_device_type: typing.Optional[str] = None
    funding_source: typing.Optional[str] = None
    receiver_account_type: typing.Optional[str] = None
    receiver_name: typing.Optional[str] = None
    reference_id: typing.Optional[str] = None
    screening_score: typing.Optional[str] = None
    sender_account_number: typing.Optional[str] = None
    sender_address: typing.Optional[str] = None
    sender_city: typing.Optional[str] = None
    sender_country: typing.Optional[str] = None
    sender_date_of_birth: typing.Optional[str] = None
    sender_name: typing.Optional[str] = None
    sender_postal_code: typing.Optional[str] = None
    sender_state: typing.Optional[str] = None
    transaction_purpose: typing.Optional[str] = None
    transaction_type: typing.Optional[str] = None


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
    config: typing.Optional['AccountHolderGroupConfig'] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class AccountHolderGroupUpdateRequest(pydantic.BaseModel):
    config: typing.Optional['AccountHolderGroupConfig'] = None
    name: typing.Optional[str] = None


class AccountNameVerificationModel(pydantic.BaseModel):
    on_file: typing.Optional['AniInformation'] = None
    request: typing.Optional['AniInformation'] = None
    request_type: typing.Optional[str] = None
    response: typing.Optional['Response'] = None


class AccountNameVerificationSource(pydantic.BaseModel):
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    on_file: typing.Optional['AniInformation'] = None
    response: typing.Optional['Response'] = None


class AccountOwnerModel(pydantic.BaseModel):
    country_of_birth: typing.Optional[str] = None
    dob: typing.Optional[str] = None
    email_address: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    occupation: typing.Optional[str] = None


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
    account_suffix: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    bank_name: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    date_sent_for_verification: typing.Optional[str] = None
    date_verified: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    name_on_account: typing.Optional[str] = None
    partner: typing.Optional[str] = None
    partner_account_link_reference_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    verification_notes: typing.Optional[str] = None
    verification_override: typing.Optional[bool] = None
    verification_status: typing.Optional[str] = None


class AchVerificationModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    verify_amount1: typing.Optional[float] = None
    verify_amount2: typing.Optional[float] = None


class Acquirer(pydantic.BaseModel):
    city: typing.Optional[str] = None
    country_code: typing.Optional[str] = None
    institution_country: typing.Optional[str] = None
    institution_id_code: typing.Optional[str] = None
    merchant_street_address: typing.Optional[str] = None
    name: typing.Optional[str] = None
    network_international_id: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    retrieval_reference_number: typing.Optional[str] = None
    state: typing.Optional[str] = None
    street_address: typing.Optional[str] = None
    system_trace_audit_number: typing.Optional[str] = None


class ActivationActions(pydantic.BaseModel):
    swap_digital_wallet_tokens_from_card_token: typing.Optional[str] = None
    terminate_reissued_source_card: typing.Optional[bool] = None


class AddressVerification(pydantic.BaseModel):
    name: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    street_address: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class AddressVerificationModel(pydantic.BaseModel):
    on_file: typing.Optional['AvsInformation'] = None
    request: typing.Optional['AvsInformation'] = None
    response: typing.Optional['Response'] = None


class AddressVerificationSource(pydantic.BaseModel):
    on_file: typing.Optional['AvsInformation'] = None
    response: typing.Optional['Response'] = None


class AdsAliasInquiryDetails(pydantic.BaseModel):
    alias_type: typing.Optional[str] = pydantic.Field(default=None, alias='aliasType')
    alias_value: typing.Optional[str] = pydantic.Field(default=None, alias='aliasValue')
    directories: typing.Optional[list['AdsDirectoryObject']] = None
    directories_names: typing.Optional[list[str]] = pydantic.Field(default=None, alias='directoriesNames')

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
    summary: typing.Optional['AdsAliasInquirySummary'] = None


class AdsAliasInquirySummary(pydantic.BaseModel):
    aliases_found: typing.Optional[int] = pydantic.Field(default=None, alias='aliasesFound')
    aliases_not_found: typing.Optional[int] = pydantic.Field(default=None, alias='aliasesNotFound')
    aliases_repeated: typing.Optional[int] = pydantic.Field(default=None, alias='aliasesRepeated')
    aliases_total: typing.Optional[int] = pydantic.Field(default=None, alias='aliasesTotal')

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
    profile: typing.Optional['AdsProfile'] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasResponse(pydantic.BaseModel):
    alias_type: typing.Optional[str] = pydantic.Field(default=None, alias='aliasType')
    alias_value: typing.Optional[str] = pydantic.Field(default=None, alias='aliasValue')
    consent: typing.Optional['AdsConsent'] = None
    created_on: typing.Optional[str] = pydantic.Field(default=None, alias='createdOn')
    identification: typing.Optional['AdsIdentification'] = None
    last_modified_on: typing.Optional[str] = pydantic.Field(default=None, alias='lastModifiedOn')
    profile: typing.Optional['AdsProfile'] = None
    status: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAliasResponseYaml(pydantic.BaseModel):
    alias_type: typing.Optional[str] = pydantic.Field(default=None, alias='aliasType')
    alias_value: typing.Optional[str] = pydantic.Field(default=None, alias='aliasValue')
    consent: typing.Optional['AdsConsent'] = None
    created_on: typing.Optional[str] = pydantic.Field(default=None, alias='createdOn')
    identification: typing.Optional['AdsIdentification'] = None
    last_modified_on: typing.Optional[str] = pydantic.Field(default=None, alias='lastModifiedOn')
    profile: typing.Optional['AdsProfile'] = None
    status: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsAssociatedIds(pydantic.BaseModel):
    id: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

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
    account_number: typing.Optional[str] = pydantic.Field(default=None, alias='accountNumber')
    account_number_type: typing.Optional[str] = pydantic.Field(
        default=None, alias="accountNumberType"
    )
    billing_address: typing.Optional['AdsBillingAddress'] = pydantic.Field(default=None, alias='billingAddress')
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
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardResponseYaml(pydantic.BaseModel):
    account_number: typing.Optional[str] = pydantic.Field(default=None, alias='accountNumber')
    account_number_type: typing.Optional[str] = pydantic.Field(
        default=None, alias="accountNumberType"
    )
    billing_address: typing.Optional['AdsBillingAddress'] = pydantic.Field(default=None, alias='billingAddress')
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
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardsResponse(pydantic.BaseModel):
    get_payment_credentials_response: typing.Optional[list['AdsCardResponse']] = pydantic.Field(default=None, alias='GetPaymentCredentialsResponse')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCardsResponseYaml(pydantic.BaseModel):
    get_payment_credentials_response: typing.Optional[list['AdsCardResponse']] = pydantic.Field(default=None, alias='GetPaymentCredentialsResponse')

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
    id: typing.Optional[str] = None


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
    id: typing.Optional[str] = None
    payment_credentials: typing.Optional[list["AdsPaymentCredentialsResponse"]] = (
        pydantic.Field(default=None, alias="paymentCredentials")
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCreateCardDetailsResponse(pydantic.BaseModel):
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias="externalId")
    id: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsCreateReportRequest(pydantic.BaseModel):
    filters: typing.Optional['AdsReportFilters'] = None
    format: typing.Optional[str] = None
    report_type: typing.Optional[str] = pydantic.Field(default=None, alias='reportType')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsDirectoryObject(pydantic.BaseModel):
    directory_name: typing.Optional[str] = pydantic.Field(default=None, alias='directoryName')
    entities: typing.Optional[list['AdsEntity']] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsEntity(pydantic.BaseModel):
    id: typing.Optional[str] = None
    preferred_for: typing.Optional[list['AdsPreferredFor']] = pydantic.Field(default=None, alias='preferredFor')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsGetByExternalIdRequest(pydantic.BaseModel):
    external_id: typing.Optional[str] = pydantic.Field(default=None, alias='externalId')
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsGetByExternalIdResponse(pydantic.BaseModel):
    associated_ids: typing.Optional[list['AdsAssociatedIds']] = pydantic.Field(default=None, alias='associatedIds')
    id: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsGetReportStatusResponse(pydantic.BaseModel):
    creation_date_time: typing.Optional[str] = pydantic.Field(default=None, alias='creationDateTime')
    data_classification: typing.Optional[str] = pydantic.Field(default=None, alias='dataClassification')
    expiration_date_time: typing.Optional[str] = pydantic.Field(default=None, alias='expirationDateTime')
    file_ids: typing.Optional[list[str]] = pydantic.Field(default=None, alias='fileIds')
    format: typing.Optional[str] = None
    id: typing.Optional[str] = None
    report_type: typing.Optional[str] = pydantic.Field(default=None, alias='reportType')
    status: typing.Optional[str] = None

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
    id: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class AdsPreferredFor(pydantic.BaseModel):
    date: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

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
    operation_type: typing.Optional[str] = pydantic.Field(default=None, alias='operationType')
    operations_count: typing.Optional[int] = pydantic.Field(default=None, alias='operationsCount')
    originator_actor_id: typing.Optional[str] = pydantic.Field(default=None, alias='originatorActorId')
    program_id: typing.Optional[str] = pydantic.Field(default=None, alias='programId')
    status_code: typing.Optional[int] = pydantic.Field(default=None, alias='statusCode')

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
    depart_date: typing.Optional[str] = None
    origination_city: typing.Optional[str] = None
    passenger_name: typing.Optional[str] = None


class AndroidPushTokenizeRequestData(pydantic.BaseModel):
    display_name: typing.Optional[str] = None
    last_digits: typing.Optional[str] = None
    network: typing.Optional[str] = None
    opaque_payment_card: typing.Optional[str] = None
    token_service_provider: typing.Optional[str] = None
    user_address: typing.Optional['AndroidPushTokenRequestAddress'] = None


class AniInformation(pydantic.BaseModel):
    card_name: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None


class AtcInformation(pydantic.BaseModel):
    atc_discrepancy_indicator: typing.Optional[str] = None
    atc_discrepancy_value: typing.Optional[float] = None
    atc_value: typing.Optional[float] = None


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
    name: typing.Optional[str] = None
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
    name: typing.Optional[str] = None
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
    account: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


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
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    order_scope: typing.Optional['OrderScope'] = None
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
    amount: typing.Optional[float] = None
    days_remaining: typing.Optional[int] = None
    uses: typing.Optional[int] = None


class AvsControlOptions(pydantic.BaseModel):
    decline_on_address_number_mismatch: typing.Optional[bool] = None
    decline_on_postal_code_mismatch: typing.Optional[bool] = None
    validate: typing.Optional[bool] = None


class AvsControls(pydantic.BaseModel):
    auth_messages: typing.Optional['AvsControlOptions'] = None
    av_messages: typing.Optional['AvsControlOptions'] = None


class AvsInformation(pydantic.BaseModel):
    postal_code: typing.Optional[str] = None
    street_address: typing.Optional[str] = None
    zip: typing.Optional[str] = None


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
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)
    account_suffix: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    name_on_account: typing.Optional[str] = None
    routing_number: typing.Optional[str] = None
    user_token: typing.Optional[str] = None
    verification_status: typing.Optional[str] = None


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
    amount: typing.Optional[float] = None
    batch_number: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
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
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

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
    bank_transfer_token: typing.Optional[str] = None
    batch_number: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    program_reserve_token: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    return_code: typing.Optional[str] = None
    return_reason: typing.Optional[str] = None
    reversal_after_45_days: typing.Optional[bool] = None
    status: typing.Optional[str] = None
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
    account_suffix: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    bank_name: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    date_sent_for_verification: typing.Optional[str] = None
    date_verified: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    name_on_account: typing.Optional[str] = None
    partner: typing.Optional[str] = None
    partner_account_link_reference_token: typing.Optional[str] = None
    token: typing.Optional[str] = None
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
    birth_place: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    getdob: typing.Optional[str] = None
    home: typing.Optional['AddressResponseModel'] = None
    identifications: typing.Optional[list['IdentificationResponseModel']] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    ownership_percentage: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    title: typing.Optional[str] = None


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
    card_allocation: typing.Optional[int] = None
    card_fulfillment_time: typing.Optional[str] = None
    card_product_token: typing.Optional[str] = None
    cards_processed: typing.Optional[int] = None
    created_time: typing.Optional[str] = None
    expedite: typing.Optional[bool] = None
    expiration_offset: typing.Optional["ExpirationOffset"] = None
    fulfillment: typing.Optional['FulfillmentResponse'] = None
    name_line1_end_index: typing.Optional[int] = None
    name_line1_start_index: typing.Optional[int] = None
    name_line_1_numeric_postfix: typing.Optional[bool] = None
    name_line_1_random_postfix: typing.Optional[bool] = None
    provider_ship_date: typing.Optional[str] = None
    provider_shipping_method: typing.Optional[str] = None
    provider_tracking_number: typing.Optional[str] = None
    token: typing.Optional[str] = None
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
    created_time: typing.Optional[str] = None
    date_established: typing.Optional[str] = None
    duns_number: typing.Optional[str] = None
    general_business_description: typing.Optional[str] = None
    history: typing.Optional[str] = None
    identifications: typing.Optional[list["IdentificationResponseModel"]] = None
    in_current_location_since: typing.Optional[str] = None
    incorporation: typing.Optional["BusinessIncorporationResponse"] = None
    international_office_locations: typing.Optional[str] = None
    ip_address: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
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
    created_time: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    identifications: typing.Optional[list["IdentificationResponseModel"]] = None
    last_modified_time: typing.Optional[str] = None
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
    address_registered_under: typing.Optional['AddressResponseModel'] = None
    incorporation_type: typing.Optional[str] = None
    is_public: typing.Optional[bool] = None
    is_regulated_entity: typing.Optional[bool] = None
    name_registered_under: typing.Optional[str] = None
    state_of_incorporation: typing.Optional[str] = None
    stock_symbol: typing.Optional[str] = None


class BusinessMetadata(pydantic.BaseModel):
    metadata: typing.Optional[dict[str, typing.Any]] = None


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
    alternative_names: typing.Optional[str] = None
    birth_place: typing.Optional[str] = None
    dob: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    home: typing.Optional['AddressResponseModel'] = None
    identifications: typing.Optional[list['IdentificationResponseModel']] = None
    last_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    title: typing.Optional[str] = None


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
    metadata: typing.Optional[dict[str, typing.Any]] = None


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
    created_time: typing.Optional[str] = None
    end_date: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
    start_date: typing.Optional[str] = None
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
    barcode: typing.Optional[str] = None
    bulk_issuance_token: typing.Optional[str] = None
    card_product_token: typing.Optional[str] = None
    chip_cvv_contactless_number: typing.Optional[str] = None
    chip_cvv_number: typing.Optional[str] = None
    contactless_exemption_counter: typing.Optional[int] = None
    contactless_exemption_total_amount: typing.Optional[float] = None
    contactless_exemption_transaction_currency: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    cvv_number: typing.Optional[str] = None
    expedite: typing.Optional[bool] = None
    expiration: typing.Optional[str] = None
    expiration_time: typing.Optional[str] = None
    fulfillment: typing.Optional["CardFulfillmentResponse"] = None
    fulfillment_status: typing.Optional[str] = None
    instrument_type: typing.Optional[str] = None
    last_four: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    new_pan_from_card_token: typing.Optional[str] = None
    pan: typing.Optional[str] = None
    pin_is_set: typing.Optional[bool] = None
    reissue_pan_from_card_token: typing.Optional[str] = None
    state: typing.Optional[str] = None
    state_reason: typing.Optional[str] = None
    token: typing.Optional[str] = None
    translate_pin_from_card_token: typing.Optional[str] = None
    user: typing.Optional["UserCardHolderResponse"] = None
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CardSecurityCodeVerification(pydantic.BaseModel):
    response: typing.Optional['Response'] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CardSwapHash(pydantic.BaseModel):
    new_card_token: typing.Optional[str] = None
    previous_card_token: typing.Optional[str] = None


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
    barcode: typing.Optional[str] = None
    bulk_issuance_token: typing.Optional[str] = None
    card: typing.Optional["CardMetadata"] = None
    card_product_token: typing.Optional[str] = None
    card_token: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    created_timestamp: typing.Optional[str] = None
    expedite: typing.Optional[bool] = None
    expiration: typing.Optional[str] = None
    expiration_time: typing.Optional[str] = None
    fulfillment: typing.Optional["CardFulfillmentRequest"] = None
    fulfillment_status: typing.Optional[str] = None
    last_four: typing.Optional[str] = None
    new_pan_from_card_token: typing.Optional[str] = None
    pan: typing.Optional[str] = None
    pin_is_set: typing.Optional[bool] = None
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    reissue_pan_from_card_token: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    user: typing.Optional["CardholderMetadata"] = None
    user_token: typing.Optional[str] = None
    validations: typing.Optional["ValidationsResponse"] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CardUpdateRequest(pydantic.BaseModel):
    expedite: typing.Optional[bool] = None
    fulfillment: typing.Optional["CardFulfillmentRequest"] = None
    metadata: typing.Optional[dict[str, typing.Any]] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class CardholderAuthenticationData(pydantic.BaseModel):
    acquirer_exemption: typing.Optional[list[str]] = None
    authentication_method: typing.Optional[str] = None
    authentication_status: typing.Optional[str] = None
    cavv_authentication_amount: typing.Optional[str] = None
    electronic_commerce_indicator: typing.Optional[str] = None
    issuer_exemption: typing.Optional[str] = None
    raw_cavv_data: typing.Optional[str] = None
    three_ds_data_quality: typing.Optional[str] = None
    three_ds_message_version: typing.Optional[str] = None
    three_ds_reference_id: typing.Optional[str] = None
    verification_result: typing.Optional[str] = None
    verification_value_created_by: typing.Optional[str] = None


class CardholderBalance(pydantic.BaseModel):
    available_balance: typing.Optional[float] = None
    balances: typing.Optional[dict[str, typing.Any]] = None
    cached_balance: typing.Optional[float] = None
    credit_balance: typing.Optional[float] = None
    currency_code: typing.Optional[str] = None
    impacted_amount: typing.Optional[float] = None
    last_updated_time: typing.Optional[str] = None
    ledger_balance: typing.Optional[float] = None
    pending_credits: typing.Optional[float] = None


class CardholderBalances(pydantic.BaseModel):
    gpa: typing.Optional['CardholderBalance'] = None
    links: typing.Optional[list['Link']] = None


class CardholderMetadata(pydantic.BaseModel):
    metadata: typing.Optional[dict[str, typing.Any]] = None


class CardholderNoteRequestModel(pydantic.BaseModel):
    created_by: typing.Optional[str] = None
    created_by_user_role: typing.Optional[str] = None
    description: typing.Optional[str] = None
    private: typing.Optional[bool] = None
    token: typing.Optional[str] = None


class CardholderNoteResponseModel(pydantic.BaseModel):
    created_by: typing.Optional[str] = None
    created_by_user_role: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    description: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    private: typing.Optional[bool] = None
    token: typing.Optional[str] = None


class CardholderNoteUpdateRequestModel(pydantic.BaseModel):
    description: typing.Optional[str] = None


class CardholderVerification(pydantic.BaseModel):
    result: typing.Optional[str] = None
    verification_method: typing.Optional[str] = None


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
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)
    credit: typing.Optional[bool] = None
    name: typing.Optional[str] = None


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
    amount: typing.Optional[float] = None
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    credit_user: typing.Optional[bool] = None
    currency_code: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    network: typing.Optional[str] = None
    network_case_id: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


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
    channel: typing.Optional[str] = None
    chargeback_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    previous_state: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ClearingAndSettlement(pydantic.BaseModel):
    overdraft_destination: typing.Optional[str] = None


class ClickToPayCheckEligibilityResponse(pydantic.BaseModel):
    image_assets: typing.Optional[list['MediaContent']] = None
    is_eligible: typing.Optional[bool] = None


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
    token: typing.Optional[str] = None


class ClickToPayStatusResponse(pydantic.BaseModel):
    status: typing.Optional[str] = None
    token: typing.Optional[str] = None
    token_reference_id: typing.Optional[str] = None


class ClientAccessTokenRequest(pydantic.BaseModel):
    application_token: typing.Optional[str] = None
    card_token: typing.Optional[str] = None


class ClientAccessTokenResponse(pydantic.BaseModel):
    application: typing.Optional['Application'] = None
    card_token: typing.Optional[str] = None
    created: typing.Optional[str] = None
    expires: typing.Optional[str] = None
    token: typing.Optional[str] = None


class CommandoModeEnables(pydantic.BaseModel):
    auth_controls: typing.Optional[list[str]] = None
    ignore_card_suspended_state: typing.Optional[bool] = None
    program_funding_source: typing.Optional[str] = None
    use_cache_balance: typing.Optional[bool] = None
    velocity_controls: typing.Optional[list[str]] = None


class CommandoModeNestedTransition(pydantic.BaseModel):
    channel: typing.Optional[str] = None
    commando_enabled: typing.Optional[bool] = None
    reason: typing.Optional[str] = None
    username: typing.Optional[str] = None


class CommandoModeResponse(pydantic.BaseModel):
    commando_mode_enables: typing.Optional["CommandoModeEnables"] = None
    created_time: typing.Optional[str] = None
    current_state: typing.Optional["CommandoModeNestedTransition"] = None
    last_modified_time: typing.Optional[str] = None
    program_gateway_funding_source_token: typing.Optional[str] = None
    real_time_standin_criteria: typing.Optional["RealTimeStandinCriteria"] = None
    token: typing.Optional[str] = None


class CommandoModeTransitionResponse(pydantic.BaseModel):
    commando_mode_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transition: typing.Optional["CommandoModeNestedTransition"] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ControlTokenRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    controltoken_type: typing.Optional[str] = None


class ControlTokenResponse(pydantic.BaseModel):
    control_token: typing.Optional[str] = None


class CurrencyConversion(pydantic.BaseModel):
    network: typing.Optional['Network'] = None


class CustomerDueDiligenceRequest(pydantic.BaseModel):
    answer: typing.Optional[str] = None
    question: typing.Optional[str] = None
    token: typing.Optional[str] = None


class CustomerDueDiligenceResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    answer: typing.Optional[str] = None
    bank: typing.Optional[str] = None
    question: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CustomerDueDiligenceUpdateResponse(pydantic.BaseModel):
    answer: typing.Optional[str] = None


class Device(pydantic.BaseModel):
    device_id: typing.Optional[str] = None
    ip_address: typing.Optional[str] = None
    language_code: typing.Optional[str] = None
    location: typing.Optional[str] = None
    name: typing.Optional[str] = None
    phone_number: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DigitalCommerceAuthenticationProgram(pydantic.BaseModel):
    billing_address_line_1: typing.Optional[str] = None
    billing_address_line_2: typing.Optional[str] = None
    billing_building_number: typing.Optional[str] = None
    billing_city: typing.Optional[str] = None
    billing_country_code: typing.Optional[str] = None
    billing_postal_code: typing.Optional[str] = None
    billing_street_name: typing.Optional[str] = None
    billing_subdivision_major: typing.Optional[str] = None
    billing_subdivision_minor: typing.Optional[str] = None
    email_address: typing.Optional[str] = None
    phone_number: typing.Optional[str] = None


class DigitalServiceProvider(pydantic.BaseModel):
    cvm_authentication_indicator: typing.Optional[str] = None
    cvm_authentication_method: typing.Optional[str] = None
    digital_service_indicator: typing.Optional[str] = None
    digital_service_provider_identifier_1: typing.Optional[str] = None
    digital_service_provider_identifier_2: typing.Optional[str] = None
    digital_service_provider_type_1: typing.Optional[str] = None
    digital_service_provider_type_2: typing.Optional[str] = None
    first_authentication_factor: typing.Optional[str] = None
    first_authentication_factor_name: typing.Optional[str] = None
    second_authentication_factor: typing.Optional[str] = None
    second_authentication_factor_name: typing.Optional[str] = None
    token_service_provider_id: typing.Optional[str] = None


class DigitalWalletAndroidPayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    device_id: typing.Optional[str] = None
    device_type: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None
    wallet_account_id: typing.Optional[str] = None


class DigitalWalletAndroidPayProvisionResponse(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    push_tokenize_request_data: typing.Optional['AndroidPushTokenizeRequestData'] = None


class DigitalWalletApplePayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    certificates: typing.Optional[list[str]] = None
    device_type: typing.Optional[str] = None
    nonce: typing.Optional[str] = None
    nonce_signature: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None


class DigitalWalletApplePayProvisionResponse(pydantic.BaseModel):
    activation_data: typing.Optional[str] = None
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    encrypted_pass_data: typing.Optional[str] = None
    ephemeral_public_key: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None


class DigitalWalletSamsungPayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    device_id: typing.Optional[str] = None
    device_type: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None
    wallet_user_id: typing.Optional[str] = None


class DigitalWalletSamsungPayProvisionResponse(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    push_tokenize_request_data: typing.Optional['SamsungPushTokenizeRequestData'] = None


class DigitalWalletToken(pydantic.BaseModel):
    address_verification: typing.Optional['AddressVerification'] = None
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    device: typing.Optional['Device'] = None
    fulfillment_status: typing.Optional[str] = None
    issuer_eligibility_decision: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    metadata: typing.Optional['DigitalWalletTokenMetadata'] = None
    state: typing.Optional[str] = None
    state_reason: typing.Optional[str] = None
    token: typing.Optional[str] = None
    token_service_provider: typing.Optional['TokenServiceProvider'] = None
    transaction_device: typing.Optional['TransactionDevice'] = None
    user: typing.Optional['UserCardHolderResponse'] = None
    wallet_provider_profile: typing.Optional['WalletProviderProfile'] = None


class DigitalWalletTokenAddressVerification(pydantic.BaseModel):
    validate: typing.Optional[bool] = None


class DigitalWalletTokenHash(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    token: typing.Optional[str] = None


class DigitalWalletTokenMetadata(pydantic.BaseModel):
    cardproduct_preferred_notification_language: typing.Optional[str] = None
    issuer_product_config_id: typing.Optional[str] = None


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
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    digital_wallet_token: typing.Optional['DigitalWalletTokenHash'] = None
    fulfillment_status: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DigitalWalletXPayProvisionRequest(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    device_id: typing.Optional[str] = None
    device_type: typing.Optional[str] = None
    provisioning_app_version: typing.Optional[str] = None
    token_requestor_id: typing.Optional[str] = None
    wallet_account_id: typing.Optional[str] = None


class DigitalWalletXPayProvisionResponse(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    push_tokenize_request_data: typing.Optional['XpayPushTokenizeRequestData'] = None


class DirectDepositAccountResponse(pydantic.BaseModel):
    account_number: typing.Optional[str] = None
    allow_immediate_credit: typing.Optional[bool] = None
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    routing_number: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class DirectDepositAccountTransitionResponse(pydantic.BaseModel):
    account_token: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    channel: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class DirectDepositFundingSourceModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)
    name: typing.Optional[str] = None


class EarlyFundsRequestModel(pydantic.BaseModel):
    bank_transfer_token: typing.Optional[str] = None


class EchoPingRequest(pydantic.BaseModel):
    payload: typing.Optional[str] = None
    token: typing.Optional[str] = None


class EchoPingResponse(pydantic.BaseModel):
    id: typing.Optional[str] = None
    payload: typing.Optional[str] = None
    success: typing.Optional[bool] = None


class ErrorMessageFromWebPushProvisioningRequest(pydantic.BaseModel):
    error_code: typing.Optional[str] = None
    error_message: typing.Optional[str] = None


class ExpirationOffset(pydantic.BaseModel):
    unit: typing.Optional[str] = None
    value: typing.Optional[int] = None


class Fee(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    name: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class FeeAttributes(pydantic.BaseModel):
    reason: typing.Optional[str] = None
    region: typing.Optional[str] = None
    status: typing.Optional[str] = None
    transaction_type: typing.Optional[str] = None


class FeeDetail(pydantic.BaseModel):
    fee: typing.Optional['Fee'] = None
    memo: typing.Optional[str] = None
    override_amount: typing.Optional[float] = pydantic.Field(
        default=None, alias="overrideAmount"
    )
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None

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
    created_time: typing.Optional[str] = None
    fee: typing.Optional['Fee'] = None
    memo: typing.Optional[str] = None
    original_fee_transaction_token: typing.Optional[str] = None
    override_amount: typing.Optional[float] = pydantic.Field(
        default=None, alias="overrideAmount"
    )
    state: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None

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
    active: typing.Optional[bool] = None
    amount: typing.Optional[float] = None
    category: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    fee_attributes: typing.Optional["FeeAttributes"] = None
    last_modified_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    name: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class FeeTransferRequest(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    fees: typing.Optional[list['FeeModel']] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class FeeTransferResponse(pydantic.BaseModel):
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    fees: typing.Optional[list['FeeDetail']] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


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
    prompt_data: typing.Optional[dict[str, typing.Any]] = None
    purchase_type: typing.Optional[str] = None


class Flex(pydantic.BaseModel):
    action: typing.Optional[str] = None
    eligible: typing.Optional[str] = None
    eligible_products: typing.Optional[list[str]] = None
    secondary_credential_identifier: typing.Optional[str] = None
    selected_product: typing.Optional[str] = None


class FraudView(pydantic.BaseModel):
    issuer_processor: typing.Optional['IssuerFraudView'] = None
    network: typing.Optional['NetworkFraudView'] = None
    network_account_intelligence_score: typing.Optional['NetworkAccountIntelligenceScore'] = None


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
    source: typing.Optional['FundingSourceModel'] = None
    source_address: typing.Optional["CardholderAddressResponse"] = None


class FundingAccountResponseModel(pydantic.BaseModel):
    account_suffix: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    date_sent_for_verification: typing.Optional[str] = None
    date_verified: typing.Optional[str] = None
    exp_date: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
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
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class GatewayLogModel(pydantic.BaseModel):
    duration: typing.Optional[int] = None
    message: typing.Optional[str] = None
    order_number: typing.Optional[str] = None
    response: typing.Optional["GatewayResponse"] = None
    timed_out: typing.Optional[bool] = None
    transaction_id: typing.Optional[str] = None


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
    account: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    custom_header: typing.Optional[dict[str, typing.Any]] = None
    last_modified_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
    oauth_token_provider: typing.Optional["OauthTokenProvider"] = None
    timeout_millis: typing.Optional[int] = None
    token: typing.Optional[str] = None
    url: typing.Optional[str] = None
    use_mtls: typing.Optional[bool] = None
    version: typing.Optional[str] = None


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
    code: typing.Optional[str] = None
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
    amount: typing.Optional[float] = None
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    fees: typing.Optional[list["FeeDetail"]] = None
    funding: typing.Optional['Funding'] = None
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    gateway_message: typing.Optional[str] = None
    gateway_token: typing.Optional[int] = None
    jit_funding: typing.Optional["JitFundingApi"] = None
    last_modified_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    response: typing.Optional['Response'] = None
    state: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class GpaReturns(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    funding: typing.Optional['Funding'] = None
    funding_source_address_token: typing.Optional[str] = None
    funding_source_token: typing.Optional[str] = None
    jit_funding: typing.Optional["JitFundingApi"] = None
    last_modified_time: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    original_order_token: typing.Optional[str] = None
    response: typing.Optional['Response'] = None
    state: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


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
    installment_plan_identifier: typing.Optional[str] = None


class IssuerFraudView(pydantic.BaseModel):
    fraud_score_reasons: typing.Optional[list[str]] = None
    recommended_action: typing.Optional[str] = None
    risk_level: typing.Optional[str] = None
    riskcontrol_tags: typing.Optional[list['RiskcontrolTags']] = None
    rule_violations: typing.Optional[list[str]] = None
    score: typing.Optional[int] = None
    triggered_rules: typing.Optional[list['TriggeredRule']] = None


class JitAccountNameVerification(pydantic.BaseModel):
    gateway: typing.Optional['AccountNameVerificationSource'] = None
    issuer: typing.Optional['AccountNameVerificationSource'] = None
    request: typing.Optional['AniInformation'] = None


class JitAddressVerification(pydantic.BaseModel):
    gateway: typing.Optional['AddressVerificationSource'] = None
    issuer: typing.Optional['AddressVerificationSource'] = None
    request: typing.Optional['AvsInformation'] = None


class JitFunding(pydantic.BaseModel):
    paymentcard_funding_source: typing.Optional['JitFundingPaymentcardFundingSource'] = None
    program_funding_source: typing.Optional['JitFundingProgramFundingSource'] = None
    programgateway_funding_source: typing.Optional['JitFundingProgramgatewayFundingSource'] = None


class JitFundingApi(pydantic.BaseModel):
    account_name_verification: typing.Optional["JitAccountNameVerification"] = None
    acting_user_token: typing.Optional[str] = None
    address_verification: typing.Optional["JitAddressVerification"] = None
    amount: typing.Optional[float] = None
    anticipated_amount_supported: typing.Optional[bool] = None
    balances: typing.Optional[dict[str, typing.Any]] = None
    business_token: typing.Optional[str] = None
    decline_reason: typing.Optional[str] = None
    incremental_authorization_jit_funding_tokens: typing.Optional[list[str]] = None
    jit_account_name_verification: typing.Optional["JitAccountNameVerification"] = None
    memo: typing.Optional[str] = None
    method: typing.Optional[str] = None
    original_jit_funding_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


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
    jit_funding: typing.Optional['JitFundingApi'] = None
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
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    manual_override: typing.Optional[bool] = None
    notes: typing.Optional[str] = None
    reference_id: typing.Optional[str] = None
    result: typing.Optional["Result"] = None
    token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class Link(pydantic.BaseModel):
    href: typing.Optional[str] = None
    method: typing.Optional[str] = None
    rel: typing.Optional[str] = None


class LoginRequestModel(pydantic.BaseModel):
    email: typing.Optional[str] = None
    password: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class LoginResponseModel(pydantic.BaseModel):
    access_token: typing.Optional['AccessTokenResponse'] = None
    user: typing.Optional['UserCardHolderResponse'] = None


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
    data: typing.Optional[str] = None
    height: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    width: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class MerchantGroupRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    mids: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class MerchantGroupResponse(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    mids: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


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
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    latitude: typing.Optional[float] = None
    longitude: typing.Optional[float] = None
    name: typing.Optional[str] = None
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
    campaign_token: typing.Optional[str] = None
    reload_amount: typing.Optional[float] = None
    trigger_amount: typing.Optional[float] = None


class Network(pydantic.BaseModel):
    conversion_rate: typing.Optional[float] = None
    dynamic_currency_conversion: typing.Optional[bool] = None
    original_amount: typing.Optional[float] = None
    original_currency_code: typing.Optional[str] = None
    settlement_data: typing.Optional['SettlementData'] = None


class NetworkAccountIntelligenceScore(pydantic.BaseModel):
    name: typing.Optional[str] = None
    service_type: typing.Optional[str] = None
    value: typing.Optional[str] = None


class NetworkFeeModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    credit_debit: typing.Optional[str] = None
    currency: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class NetworkFraudView(pydantic.BaseModel):
    account_risk_score: typing.Optional[str] = None
    account_risk_score_reason_code: typing.Optional[str] = None
    card_not_present_transaction_risk_score: typing.Optional[str] = None
    dii_score: typing.Optional[str] = None
    dii_score_reason_code: typing.Optional[str] = None
    transaction_account_attack_intelligence_score: typing.Optional[str] = None
    transaction_risk_score: typing.Optional[int] = None
    transaction_risk_score_reason_code: typing.Optional[str] = None
    transaction_risk_score_reason_description: typing.Optional[str] = None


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
    deferred_hold_by: typing.Optional[str] = None
    entry_device_type: typing.Optional[str] = None
    fast_funds_enabled: typing.Optional[bool] = None
    funding_source: typing.Optional[str] = None
    reference_id: typing.Optional[str] = None
    screening_score: typing.Optional[str] = None
    sender_account_number: typing.Optional[str] = None
    sender_account_type: typing.Optional[str] = None
    sender_address: typing.Optional[str] = None
    sender_city: typing.Optional[str] = None
    sender_country: typing.Optional[str] = None
    sender_date_of_birth: typing.Optional[str] = None
    sender_name: typing.Optional[str] = None
    sender_postal_code: typing.Optional[str] = None
    sender_state: typing.Optional[str] = None
    transaction_purpose: typing.Optional[str] = None
    transaction_type: typing.Optional[str] = None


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
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class PasswordUpdateModel(pydantic.BaseModel):
    current_password: typing.Optional[str] = None
    new_password: typing.Optional[str] = None


class PaymentCardFundingSourceModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)
    account_suffix: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    business_token: typing.Optional[str] = None
    exp_date: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class PaymentCardResponseModel(pydantic.BaseModel):
    account_suffix: typing.Optional[str] = None
    account_type: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    exp_date: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    user_token: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class PaymentFacilitatorModel(pydantic.BaseModel):
    city: typing.Optional[str] = None
    country_code: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    street_address: typing.Optional[str] = None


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
    amount: typing.Optional[float] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    recipient_business_token: typing.Optional[str] = None
    recipient_user_token: typing.Optional[str] = None
    sender_business_token: typing.Optional[str] = None
    sender_user_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class PinRequest(pydantic.BaseModel):
    control_token: typing.Optional[str] = None
    pin: typing.Optional[str] = None


class PinRevealRequest(pydantic.BaseModel):
    cardholder_verification_method: typing.Optional[str] = None
    control_token: typing.Optional[str] = None


class PingResponse(pydantic.BaseModel):
    env: typing.Optional[str] = None
    id: typing.Optional[str] = None
    revision: typing.Optional[str] = None
    success: typing.Optional[bool] = None
    timestamp: typing.Optional[str] = None
    version: typing.Optional[str] = None


class Poi(pydantic.BaseModel):
    atm: typing.Optional[bool] = None
    ecommerce: typing.Optional[bool] = None
    other: typing.Optional['OtherPoi'] = None


class Pos(pydantic.BaseModel):
    card_data_input_capability: typing.Optional[str] = None
    card_holder_presence: typing.Optional[bool] = None
    card_presence: typing.Optional[bool] = None
    cardholder_authentication_method: typing.Optional[str] = None
    country_code: typing.Optional[str] = None
    county: typing.Optional[str] = None
    is_installment: typing.Optional[bool] = None
    is_recurring: typing.Optional[bool] = None
    pan_entry_mode: typing.Optional[str] = None
    partial_approval_capable: typing.Optional[bool] = None
    pin_entry_mode: typing.Optional[str] = None
    pin_present: typing.Optional[bool] = None
    purchase_amount_only: typing.Optional[bool] = None
    special_condition_indicator: typing.Optional[str] = None
    state: typing.Optional[str] = None
    terminal_attendance: typing.Optional[str] = None
    terminal_id: typing.Optional[str] = None
    terminal_location: typing.Optional[str] = None
    terminal_type: typing.Optional[str] = None
    transaction_initiated_by: typing.Optional[str] = None
    transaction_initiated_category: typing.Optional[str] = None
    zip: typing.Optional[str] = None


class PreKycControls(pydantic.BaseModel):
    balance_max: typing.Optional[float] = None
    cash_access_enabled: typing.Optional[bool] = None
    enable_non_program_loads: typing.Optional[bool] = None
    international_enabled: typing.Optional[bool] = None
    is_reloadable_pre_kyc: typing.Optional[bool] = None


class PrecedingTransaction(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    token: typing.Optional[str] = None


class Program(pydantic.BaseModel):
    long_code: typing.Optional[str] = None
    program_id: typing.Optional[str] = None
    short_code: typing.Optional[str] = None


class ProgramFundingSourceModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)
    name: typing.Optional[str] = None


class ProgramFundingSourceRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class ProgramFundingSourceResponse(pydantic.BaseModel):
    account: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class ProgramFundingSourceUpdateRequest(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    name: typing.Optional[str] = None


class ProgramGatewayFundingSourceModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    is_default_account: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)
    name: typing.Optional[str] = None


class ProgramReserveAccountBalance(pydantic.BaseModel):
    available_balance: typing.Optional[float] = None
    balances: typing.Optional[dict[str, typing.Any]] = None
    credit_balance: typing.Optional[float] = None
    currency_code: typing.Optional[str] = None
    ledger_balance: typing.Optional[float] = None
    pending_credits: typing.Optional[float] = None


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
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    is_collateral: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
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
    amount: typing.Optional[float] = None
    business_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    fees: typing.Optional[list["FeeDetail"]] = None
    jit_funding: typing.Optional["JitFundingApi"] = None
    memo: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None
    type_token: typing.Optional[str] = None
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
    program_funding_source_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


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
    created_time: typing.Optional[str] = None
    currency_code: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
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
    created_time: typing.Optional[str] = None
    exp_date: typing.Optional[str] = None
    fast_fund_transfer_eligible: typing.Optional[bool] = None
    gambling_fund_transfer_eligible: typing.Optional[bool] = None
    last_four: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    name_on_card: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    state: typing.Optional[str] = None
    token: typing.Optional[str] = None


class RealTimeFeeGroup(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    created_time: typing.Optional[str] = None
    fee_tokens: typing.Optional[list[str]] = None
    last_modified_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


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
    enabled: typing.Optional[bool] = None
    include_application_errors: typing.Optional[bool] = None
    include_connection_errors: typing.Optional[bool] = None
    include_response_timeouts: typing.Optional[bool] = None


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
    code: typing.Optional[str] = None
    memo: typing.Optional[str] = None


class Result(pydantic.BaseModel):
    codes: typing.Optional[list['ResultCode']] = None
    status: typing.Optional[str] = None


class ResultCode(pydantic.BaseModel):
    code: typing.Optional[str] = None
    message: typing.Optional[str] = None


class RiskAssessment(pydantic.BaseModel):
    score: typing.Optional[str] = None
    version: typing.Optional[str] = None


class RiskcontrolTags(pydantic.BaseModel):
    rule_name: typing.Optional[str] = None
    tag: typing.Optional[str] = None
    values: typing.Optional[list[str]] = None


class SamsungPushTokenizeRequestData(pydantic.BaseModel):
    card_type: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    extra_provision_payload: typing.Optional[str] = None
    last_digits: typing.Optional[str] = None
    network: typing.Optional[str] = None
    token_service_provider: typing.Optional[str] = None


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
    amount: typing.Optional[float] = None
    conversion_rate: typing.Optional[float] = None
    currency_code: typing.Optional[str] = None


class Shipping(pydantic.BaseModel):
    care_of_line: typing.Optional[str] = None
    method: typing.Optional[str] = None
    recipient_address: typing.Optional['FulfillmentAddressRequest'] = None
    return_address: typing.Optional['FulfillmentAddressRequest'] = None


class SimulationResponseModel(pydantic.BaseModel):
    raw_iso8583: typing.Optional[dict[str, typing.Any]] = None
    transaction: typing.Optional['TransactionModel'] = None


class SpendControlAssociation(pydantic.BaseModel):
    account_template_token: typing.Optional[str] = None
    card_product_token: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class SsnResponseModel(pydantic.BaseModel):
    nin: typing.Optional[str] = None
    sin: typing.Optional[str] = None
    ssn: typing.Optional[str] = None
    tin: typing.Optional[str] = None


class StopOrderRequest(pydantic.BaseModel):
    duration: typing.Optional[int] = None
    duration_unit: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    stop_reason: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None


class StopOrderResponse(pydantic.BaseModel):
    card_token: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    duration: typing.Optional[int] = None
    duration_unit: typing.Optional[str] = None
    expiry_time: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
    merchant_id: typing.Optional[str] = None
    merchant_name: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    status: typing.Optional[str] = None
    stop_order_token: typing.Optional[str] = None
    stop_reason: typing.Optional[str] = None
    transaction_token: typing.Optional[str] = None
    update_reason: typing.Optional[str] = None
    user_token: typing.Optional[str] = None


class StopOrderUpdateRequest(pydantic.BaseModel):
    duration: typing.Optional[int] = None
    duration_unit: typing.Optional[str] = None
    reason_description: typing.Optional[str] = None
    status: typing.Optional[str] = None
    update_reason: typing.Optional[str] = None


class StoreResponseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    contact: typing.Optional[str] = None
    contact_email: typing.Optional[str] = None
    country: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    keyed_auth_cvv_enforced: typing.Optional[bool] = None
    last_modified_time: typing.Optional[str] = None
    latitude: typing.Optional[float] = None
    longitude: typing.Optional[float] = None
    merchant_token: typing.Optional[str] = None
    mid: typing.Optional[str] = None
    name: typing.Optional[str] = None
    network_mid: typing.Optional[str] = None
    partial_approval_capable: typing.Optional[bool] = None
    partial_auth_flag: typing.Optional[bool] = None
    phone: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    province: typing.Optional[str] = None
    state: typing.Optional[str] = None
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
    name: typing.Optional[str] = None
    value: typing.Optional[str] = None


class TerminalModel(pydantic.BaseModel):
    card_presence: typing.Optional[str] = None
    cardholder_presence: typing.Optional[str] = None
    partial_approval_capable: typing.Optional[str] = None
    pin_present: typing.Optional[str] = None
    special_condition_indicator: typing.Optional[str] = None
    tid: typing.Optional[str] = None
    transaction_initiated_by: typing.Optional[str] = None
    transaction_initiated_category: typing.Optional[str] = None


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
    pan_reference_id: typing.Optional[str] = None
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
    address: typing.Optional[str] = None
    business_registration_id: typing.Optional[str] = None
    business_registration_id_type: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country_code: typing.Optional[str] = None
    country_of_origin: typing.Optional[str] = None
    customer_service_phone: typing.Optional[str] = None
    geographic_coordinates: typing.Optional[str] = None
    independent_sales_organization_id: typing.Optional[str] = None
    legal_business_name: typing.Optional[str] = None
    mcc: typing.Optional[str] = None
    mcc_groups: typing.Optional[list[str]] = None
    merchant_tax_id: typing.Optional[str] = None
    merchant_vat_registration_id: typing.Optional[str] = None
    mid: typing.Optional[str] = None
    name: typing.Optional[str] = None
    network_assigned_id: typing.Optional[str] = None
    network_mid: typing.Optional[str] = None
    payment_facilitator_id: typing.Optional[str] = None
    payment_facilitator_name: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    poi: typing.Optional['TerminalModel'] = None
    postal_code: typing.Optional[str] = None
    service_geographic_coordinates: typing.Optional[str] = None
    special_merchant_id: typing.Optional[str] = None
    state: typing.Optional[str] = None
    sub_merchant_id: typing.Optional[str] = None
    transfer_service_provider_name: typing.Optional[str] = None
    url: typing.Optional[str] = None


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
    binding_id: typing.Optional[str] = None
    ip_address: typing.Optional[str] = None
    location: typing.Optional[str] = None
    phone_number: typing.Optional[str] = None


class TransactionMetadata(pydantic.BaseModel):
    airline: typing.Optional['Airline'] = None
    authorization_life_cycle: typing.Optional[int] = None
    cross_border_transaction: typing.Optional[bool] = None
    is_deferred_authorization: typing.Optional[bool] = None
    is_lodging_auto_rental: typing.Optional[bool] = None
    lodging_auto_rental_start_date: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    moto_indicator: typing.Optional[str] = None
    one_leg_out: typing.Optional[bool] = None
    payment_channel: typing.Optional[str] = None
    special_purchase_id: typing.Optional[str] = None
    transaction_category: typing.Optional[str] = None
    transit: typing.Optional['Transit'] = None


class TransactionModel(pydantic.BaseModel):
    account_funding: typing.Optional["AccountFunding"] = None
    account_name_verification: typing.Optional["AccountNameVerificationModel"] = None
    account_owner: typing.Optional["AccountOwnerModel"] = None
    accounts: typing.Optional[list["AccountBalance"]] = None
    acquirer: typing.Optional["Acquirer"] = None
    acquirer_fee_amount: typing.Optional[float] = None
    acquirer_reference_data: typing.Optional[str] = None
    acquirer_reference_id: typing.Optional[str] = None
    acting_user_token: typing.Optional[str] = None
    address_verification: typing.Optional["AddressVerificationModel"] = None
    advice_reason_code: typing.Optional[str] = None
    advice_reason_details: typing.Optional[str] = None
    amount: typing.Optional[float] = None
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
    state: typing.Optional[str] = None
    store: typing.Optional["StoreResponseModel"] = None
    strong_customer_authentication: typing.Optional[
        "StrongCustomerAuthenticationModel"
    ] = None
    sub_type: typing.Optional[str] = None
    subnetwork: typing.Optional[str] = None
    to_account: typing.Optional[str] = None
    token: typing.Optional[str] = None
    transaction_attributes: typing.Optional[dict[str, typing.Any]] = None
    transaction_metadata: typing.Optional["TransactionMetadata"] = None
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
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
    transaction_type: typing.Optional[str] = None
    transportation_mode: typing.Optional[str] = None


class TriggeredRule(pydantic.BaseModel):
    alert: typing.Optional[bool] = None
    entity_type: typing.Optional[str] = None
    rule_name: typing.Optional[str] = None
    suppress_alert: typing.Optional[bool] = None
    tags: typing.Optional[list['Tag']] = None


class UnloadRequestModel(pydantic.BaseModel):
    amount: typing.Optional[float] = None
    funding_source_address_token: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    original_order_token: typing.Optional[str] = None
    tags: typing.Optional[str] = None
    token: typing.Optional[str] = None


class UserAccountsBalanceResponse(pydantic.BaseModel):
    account_balances: typing.Optional[list['AccountBalance']] = None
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
    created_time: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    gender: typing.Optional[str] = None
    honorific: typing.Optional[str] = None
    id_card_expiration_date: typing.Optional[str] = None
    id_card_number: typing.Optional[str] = None
    identifications: typing.Optional[list["IdentificationResponseModel"]] = None
    ip_address: typing.Optional[str] = None
    last_modified_time: typing.Optional[str] = None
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
    amount_limit: typing.Optional[float] = None
    approvals_only: typing.Optional[bool] = None
    association: typing.Optional["SpendControlAssociation"] = None
    available: typing.Optional['Available'] = None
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
    country_code: typing.Optional[str] = pydantic.Field(default=None, alias='countryCode')
    emails: typing.Optional[list[str]] = None
    external_consumer_i_d: typing.Optional[str] = pydantic.Field(default=None, alias='externalConsumerID')
    first_name: typing.Optional[str] = pydantic.Field(default=None, alias='firstName')
    last_name: typing.Optional[str] = pydantic.Field(default=None, alias='lastName')
    locale: typing.Optional[str] = None
    middle_name: typing.Optional[str] = pydantic.Field(default=None, alias='middleName')
    phones: typing.Optional[list[str]] = None
    state: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayEnrollCardsRequest(pydantic.BaseModel):
    card: typing.Optional['VisaClickToPayCard'] = None
    user_token: typing.Optional[str] = pydantic.Field(default=None, alias='userToken')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayEnrollRequest(pydantic.BaseModel):
    card: typing.Optional['VisaClickToPayCard'] = None
    user: typing.Optional['VisaClickToPayUser'] = None


class VisaClickToPayGetUserDataResponse(pydantic.BaseModel):
    data: typing.Optional[list['VisaClickToPayUserData']] = None


class VisaClickToPayIntent(pydantic.BaseModel):
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')
    value: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayPaymentInstrument(pydantic.BaseModel):
    account_number: typing.Optional[str] = pydantic.Field(default=None, alias='accountNumber')
    billing_address: typing.Optional['VisaClickToPayBillingAddress'] = pydantic.Field(default=None, alias='billingAddress')
    expiration_date: typing.Optional[str] = pydantic.Field(default=None, alias='expirationDate')
    name_on_card: typing.Optional[str] = pydantic.Field(default=None, alias='nameOnCard')
    payment_account_reference: typing.Optional[str] = pydantic.Field(default=None, alias='paymentAccountReference')
    status: typing.Optional[str] = None
    token_details: typing.Optional[dict[str, typing.Any]] = pydantic.Field(default=None, alias='tokenDetails')
    type_: typing.Optional[str] = pydantic.Field(default=None, alias='type')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayResponse(pydantic.BaseModel):
    request_trace_id: typing.Optional[str] = pydantic.Field(default=None, alias='requestTraceId')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayStatusDetails(pydantic.BaseModel):
    error_details: typing.Optional[list[dict[str, typing.Any]]] = pydantic.Field(default=None, alias='errorDetails')
    intent: typing.Optional['VisaClickToPayIntent'] = None
    status: typing.Optional[str] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisaClickToPayStatusResponse(pydantic.BaseModel):
    consumer_information: typing.Optional[dict[str, typing.Any]] = pydantic.Field(
        default=None, alias="consumerInformation"
    )
    details: typing.Optional[list["VisaClickToPayStatusDetails"]] = None
    status: typing.Optional[str] = None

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
    consumer_information: typing.Optional['VisaClickToPayConsumerInformation'] = pydantic.Field(default=None, alias='consumerInformation')
    intent: typing.Optional['VisaClickToPayIntent'] = None
    payment_instruments: typing.Optional[list['VisaClickToPayPaymentInstrument']] = pydantic.Field(default=None, alias='paymentInstruments')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class WalletProviderCardOnFile(pydantic.BaseModel):
    address_verification: typing.Optional['DigitalWalletTokenAddressVerification'] = None
    enabled: typing.Optional[bool] = None


class WalletProviderProfile(pydantic.BaseModel):
    account: typing.Optional['Account'] = None
    device_score: typing.Optional[str] = None
    pan_source: typing.Optional[str] = None
    reason_code: typing.Optional[str] = None
    recommendation_reasons: typing.Optional[list[str]] = None
    risk_assessment: typing.Optional['RiskAssessment'] = None


class WebPushProvisioning(pydantic.BaseModel):
    wpp_apple_card_template_id: typing.Optional[str] = None
    wpp_apple_partner_id: typing.Optional[str] = None
    wpp_google_piaid: typing.Optional[str] = None


class WebPushProvisioningApplePayJwsHeader(pydantic.BaseModel):
    kid: typing.Optional[str] = None


class WebPushProvisioningApplePayJwsModel(pydantic.BaseModel):
    header: typing.Optional['WebPushProvisioningApplePayJwsHeader'] = None
    payload: typing.Optional[str] = None
    protected: typing.Optional[str] = None
    signature: typing.Optional[str] = None


class WebPushProvisioningApplePayJwtResponse(pydantic.BaseModel):
    jws: typing.Optional['WebPushProvisioningApplePayJwsModel'] = None
    state: typing.Optional[str] = None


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
    basic_auth_password: typing.Optional[str] = None
    basic_auth_username: typing.Optional[str] = None
    custom_header: typing.Optional[dict[str, typing.Any]] = None
    secret: typing.Optional[str] = None
    signature_algorithm: typing.Optional[str] = None
    url: typing.Optional[str] = None
    use_mtls: typing.Optional[bool] = None


class WebhookPingModel(pydantic.BaseModel):
    pings: typing.Optional[list['EchoPingRequest']] = None


class WebhookRequestModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional['WebhookConfigRequestModel'] = None
    events: typing.Optional[list[str]] = None
    name: typing.Optional[str] = None
    token: typing.Optional[str] = None


class WebhookResponseModel(pydantic.BaseModel):
    active: typing.Optional[bool] = None
    config: typing.Optional['WebhookConfigResponseModel'] = None
    created_time: typing.Optional[str] = None
    events: typing.Optional[list[str]] = None
    last_modified_time: typing.Optional[str] = None
    name: typing.Optional[str] = None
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
    card_type: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    extra_provision_payload: typing.Optional[str] = None
    last_digits: typing.Optional[str] = None
    network: typing.Optional[str] = None
    token_service_provider: typing.Optional[str] = None


class CreateCardForAccountApplicationJson(pydantic.BaseModel):
    pass


ListStatementLedgerEntries200Response = list[LedgerEntry]


class DeleteAdditionalAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class CreateAliasHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class GetAliasIdByValue200Response(pydantic.BaseModel):
    id: typing.Optional[str] = None


class GetAliasIdByValueApplicationJson(pydantic.BaseModel):
    alias_value: typing.Optional[str] = pydantic.Field(default=None, alias='aliasValue')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class GetAliasIdByValueHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class GetAliasByExternalIdHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


InquireAliasAvailability200Response = list[AdsAliasInquiryResponse]


class InquireAliasAvailabilityHeaders(pydantic.BaseModel):
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


ResolveAlias200Response = list[AdsAliasResolveResponse]


class ResolveAliasHeaders(pydantic.BaseModel):
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


class GetAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class UpdateAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class DeleteAliasByIdHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class CreateAdditionalAliasesHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class GetCardsByAliasHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class CreateCardByAliasHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class UpdateAliasStatusApplicationJson(pydantic.BaseModel):
    status: typing.Optional[str] = None


class UpdateAliasStatusHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class GetCardByCardTokenHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class UpdatePaymentCredentialHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class DeletePaymentCredentialHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class CreateReport200Response(pydantic.BaseModel):
    report_id: typing.Optional[str] = pydantic.Field(default=None, alias='reportId')

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CreateReportHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class GetReportByIdHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


GetFileByReportAndFileId200Response = list[AdsReportFileResponse]


class GetFileByReportAndFileIdHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    participant_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='participant-id')


class GetClicktopayMastercardCheckeligibilityHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


class PostClicktopayMastercardEnrollHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


class GetClicktopayMastercardStatusTokenHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


class UpdateCardInfoHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    external_consumer_id_owner_bid: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='external-consumer-id-owner-bid')


class DeleteCardInfoHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    external_consumer_id_owner_bid: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='external-consumer-id-owner-bid')


class EnrollCardholderHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    external_consumer_id_owner_bid: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='external-consumer-id-owner-bid')


class EnrollCardHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    external_consumer_id_owner_bid: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='external-consumer-id-owner-bid')


class GetUserDataHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    external_consumer_id_owner_bid: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='external-consumer-id-owner-bid')


class GetStatusHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    external_consumer_id_owner_bid: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='external-consumer-id-owner-bid')


class UpdateCardHolderInfoHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')
    external_consumer_id_owner_bid: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='external-consumer-id-owner-bid')


class DeleteCardHolderInfoHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


class GenerateApplePayWPPJWTHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


class SendOPCDataToGooglePayHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


class GetWPPParametersHeaders(pydantic.BaseModel):
    req_sys_id: typing.Optional[str] = pydantic.Field(default=None, serialization_alias='req-sys-id')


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
