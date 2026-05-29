from __future__ import annotations

import typing

from clientele import api as clientele_api
from src.marqeta import config, schemas

client = clientele_api.APIClient(config=config.Config())

# Sentinel status code used to represent the OpenAPI "default" response in a
# response_map. clientele requires response_map keys to be valid HTTP status
# codes (100-599) and matches on exact status code, so we use an otherwise
# unused code here as a stand-in for the catch-all default response.
default = 599


@client.get("/acceptedcountries")
def get_acceptedcountries(
    result: schemas.AcceptedCountriesListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    name: typing.Optional[str] = None,
    whitelist: typing.Optional[bool] = None,
    search_type: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AcceptedCountriesListResponse:
    """Lists all accepted countries"""
    return result


@client.get("/acceptedcountries/{token}")
def get_acceptedcountries_token(
    result: schemas.AcceptedCountriesModel,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.AcceptedCountriesModel:
    """Returns a specific accepted country"""
    return result


@client.get("/accountholdergroups")
def get_accountholdergroups(
    result: schemas.AccountHolderGroupListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AccountHolderGroupListResponse:
    """Lists account holder groups"""
    return result


@client.post("/accountholdergroups")
def post_accountholdergroups(
    result: schemas.AccountHolderGroupResponse, data: schemas.AccountHolderGroupRequest
) -> schemas.AccountHolderGroupResponse:
    """Creates an account holder group object"""
    return result


@client.get("/accountholdergroups/{token}")
def get_accountholdergroups_token(
    result: schemas.AccountHolderGroupResponse, token: str
) -> schemas.AccountHolderGroupResponse:
    """Returns a specific account holder group object"""
    return result


@client.put("/accountholdergroups/{token}")
def put_accountholdergroups_token(
    result: schemas.AccountHolderGroupResponse,
    data: schemas.AccountHolderGroupUpdateRequest,
    token: str,
) -> schemas.AccountHolderGroupResponse:
    """Updates an account holder group object"""
    return result


@client.get(
    "/accounts", response_map={200: schemas.AccountsPage, default: schemas.Error}
)
def list_accounts(
    result: schemas.AccountsPage | schemas.Error,
    card_token: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    light_response: typing.Optional[bool] = None,
    secured_account_token: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
) -> schemas.AccountsPage | schemas.Error:
    """List accounts

        Retrieve an array of credit accounts.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.get(
    "/accounts/{account_token}",
    response_map={200: schemas.AccountResponse, default: schemas.Error},
)
def retrieve_account(
    result: schemas.AccountResponse | schemas.Error,
    account_token: str,
    effective_fee_schedule_only: typing.Optional[bool] = None,
    light_response: typing.Optional[bool] = None,
) -> schemas.AccountResponse | schemas.Error:
    """Retrieve account

    Retrieve a credit account.
    """
    return result


@client.put(
    "/accounts/{account_token}",
    response_map={200: schemas.AccountResponse, default: schemas.Error},
)
def update_account(
    result: schemas.AccountResponse | schemas.Error,
    data: schemas.AccountUpdateReq,
    account_token: str,
) -> schemas.AccountResponse | schemas.Error:
    """Update account

    Update a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/accounttransitions",
    response_map={200: schemas.AccountTransitionsPage, default: schemas.Error},
)
def list_account_transitions(
    result: schemas.AccountTransitionsPage | schemas.Error,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AccountTransitionsPage | schemas.Error:
    """List account transitions

        Retrieve an array of transitions on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/accounttransitions",
    response_map={201: schemas.AccountTransitionResponse, default: schemas.Error},
)
def transition_account(
    result: schemas.AccountTransitionResponse | schemas.Error,
    data: schemas.AccountTransitionReq,
    account_token: str,
) -> schemas.AccountTransitionResponse | schemas.Error:
    """Transition account status

    Transition a credit account to a new status.
    """
    return result


@client.get(
    "/accounts/{account_token}/accounttransitions/{token}",
    response_map={200: schemas.AccountTransitionResponse, default: schemas.Error},
)
def get_account_transition(
    result: schemas.AccountTransitionResponse | schemas.Error,
    account_token: str,
    token: str,
) -> schemas.AccountTransitionResponse | schemas.Error:
    """Retrieve account transition

    Retrieve a transition for a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/adjustments",
    response_map={200: schemas.AccountAdjustmentPage, default: schemas.Error},
)
def get_adjustments_by_account(
    result: schemas.AccountAdjustmentPage | schemas.Error,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
) -> schemas.AccountAdjustmentPage | schemas.Error:
    """List account adjustments

        Retrieve an array of adjustments for a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/adjustments",
    response_map={201: schemas.AccountAdjustmentResponse, default: schemas.Error},
)
def create_adjustment_for_account(
    result: schemas.AccountAdjustmentResponse | schemas.Error,
    data: schemas.AccountAdjustmentReq,
    account_token: str,
) -> schemas.AccountAdjustmentResponse | schemas.Error:
    """Create account adjustment

    Create an adjustment for an existing credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/adjustments/{adjustment_token}",
    response_map={200: schemas.AccountAdjustmentResponse, default: schemas.Error},
)
def retrieve_adjustment(
    result: schemas.AccountAdjustmentResponse | schemas.Error,
    account_token: str,
    adjustment_token: str,
) -> schemas.AccountAdjustmentResponse | schemas.Error:
    """Retrieve account adjustment

    Retrieve an adjustment for a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/billingcycle",
    response_map={200: schemas.AccountBillingCycleResponse, default: schemas.Error},
)
def retrieve_billing_cycle_for_account(
    result: schemas.AccountBillingCycleResponse | schemas.Error, account_token: str
) -> schemas.AccountBillingCycleResponse | schemas.Error:
    """Get billing cycle by account token

    Retrieves the billing cycle details for a specific account token.
    """
    return result


@client.get(
    "/accounts/{account_token}/bundletransitions",
    response_map={200: schemas.AccountBundleTransitionsPage, default: schemas.Error},
)
def list_account_bundle_transitions(
    result: schemas.AccountBundleTransitionsPage | schemas.Error,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AccountBundleTransitionsPage | schemas.Error:
    """List account bundle transitions

        Retrieve an array of bundle transitions on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/bundletransitions",
    response_map={201: schemas.AccountBundleTransitionResponse, default: schemas.Error},
)
def transition_account_bundle(
    result: schemas.AccountBundleTransitionResponse | schemas.Error,
    data: schemas.AccountBundleTransitionReq,
    account_token: str,
) -> schemas.AccountBundleTransitionResponse | schemas.Error:
    """Transition account bundle

    Transition a credit account to a new bundle.
    """
    return result


@client.get(
    "/accounts/{account_token}/bundletransitions/{token}",
    response_map={200: schemas.AccountBundleTransitionResponse, default: schemas.Error},
)
def get_account_bundle_transition(
    result: schemas.AccountBundleTransitionResponse | schemas.Error,
    account_token: str,
    token: str,
) -> schemas.AccountBundleTransitionResponse | schemas.Error:
    """Retrieve account bundle transition

    Retrieve a bundle transition for a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/cards",
    response_map={200: schemas.AccountCardsPage, default: schemas.Error},
)
def get_cards_by_account(
    result: schemas.AccountCardsPage | schemas.Error,
    account_token: str,
    status: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AccountCardsPage | schemas.Error:
    """List account cards

        Retrieve an array of cards for a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/cards",
    response_map={201: schemas.CardResponse, default: schemas.Error},
)
def create_card_for_account(
    result: schemas.CardResponse | schemas.Error,
    data: schemas.CreateCardForAccountApplicationJson,
    account_token: str,
) -> schemas.CardResponse | schemas.Error:
    """Create account card

        Create a credit card for an existing credit account.

    [NOTE]
    You can ship cards to an address different from the <</core-api/users, user>> address.
    After creating a card, send a `PUT` request to the `/cards` endpoint with the new address in the `fulfillment.shipping` object.
    For more, see <</core-api/cards#putCardsToken, Update card>>.
    """
    return result


@client.get(
    "/accounts/{account_token}/cards/{card_token}",
    response_map={200: schemas.CardResponse, default: schemas.Error},
)
def get_card_by_account(
    result: schemas.CardResponse | schemas.Error, account_token: str, card_token: str
) -> schemas.CardResponse | schemas.Error:
    """Retrieve account card

    Retrieve a credit card for a credit account.
    """
    return result


@client.post(
    "/accounts/{account_token}/creditbalancerefunds",
    response_map={
        201: schemas.AccountCreditBalanceRefundResponse,
        default: schemas.Error,
    },
)
def create_balance_refund(
    result: schemas.AccountCreditBalanceRefundResponse | schemas.Error,
    data: schemas.AccountCreditBalanceRefundReq,
    account_token: str,
) -> schemas.AccountCreditBalanceRefundResponse | schemas.Error:
    """Create balance refund

    Create a new balance refund, which can be issued to the account holder if their credit account balance is negative.
    """
    return result


@client.get(
    "/accounts/{account_token}/delinquencystate",
    response_map={200: schemas.DelinquencyStateResponse, default: schemas.Error},
)
def retrieve_delinquency_state(
    result: schemas.DelinquencyStateResponse | schemas.Error, account_token: str
) -> schemas.DelinquencyStateResponse | schemas.Error:
    """Retrieve delinquency state

        Retrieve details of the current delinquency state of a credit account.

    An account is delinquent when it is past due on payments and current when it is up to date on payments.
    """
    return result


@client.get(
    "/accounts/{account_token}/delinquencystate/transitions",
    response_map={
        200: schemas.DelinquencyTransitionsResponsePage,
        default: schemas.Error,
    },
)
def retrieve_delinquency_transitions(
    result: schemas.DelinquencyTransitionsResponsePage | schemas.Error,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.DelinquencyTransitionsResponsePage | schemas.Error:
    """List delinquency state transitions

        Retrieve an array of delinquency state transitions for a credit account.

    A delinquency state transition occurs when an account's delinquency state transitions between delinquent and current.
    An account becomes delinquent when it falls behind on payments and becomes current when payments are made up to date.
    """
    return result


@client.get(
    "/accounts/{account_token}/delinquencystate/transitions/{delinquency_transition_token}",
    response_map={200: schemas.DelinquencyTransitionResponse, default: schemas.Error},
)
def retrieve_delinquency_transition(
    result: schemas.DelinquencyTransitionResponse | schemas.Error,
    account_token: str,
    delinquency_transition_token: str,
) -> schemas.DelinquencyTransitionResponse | schemas.Error:
    """Retrieve delinquency state transition

        Retrieve a specific delinquency state transition on a credit account.

    A delinquency state transition occurs when an account's delinquency state transitions between delinquent and current.
    An account becomes delinquent when it falls behind on payments and becomes current when payments are made up to date.
    """
    return result


@client.get(
    "/accounts/{account_token}/disputes",
    response_map={200: schemas.DisputeResponsePage, default: schemas.Error},
)
def get_disputes_by_account(
    result: schemas.DisputeResponsePage | schemas.Error,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    ledger_entry_tokens: typing.Optional[list[str]] = None,
    statuses: typing.Optional[list[schemas.DisputeStatus]] = None,
) -> schemas.DisputeResponsePage | schemas.Error:
    """List account disputes

        Retrieve an array of disputes on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/disputes",
    response_map={201: schemas.DisputeResponse, default: schemas.Error},
)
def create_dispute_for_account(
    result: schemas.DisputeResponse | schemas.Error,
    data: schemas.DisputeCreateReq,
    account_token: str,
) -> schemas.DisputeResponse | schemas.Error:
    """Create account dispute

    Create a dispute of a journal entry on a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/disputes/{dispute_token}",
    response_map={200: schemas.DisputeResponse, default: schemas.Error},
)
def retrieve_dispute(
    result: schemas.DisputeResponse | schemas.Error,
    account_token: str,
    dispute_token: str,
) -> schemas.DisputeResponse | schemas.Error:
    """Retrieve account dispute

    Retrieve a dispute from a credit account.
    """
    return result


@client.post(
    "/accounts/{account_token}/disputes/{dispute_token}/transitions",
    response_map={201: schemas.DisputeTransitionResponse, default: schemas.Error},
)
def transition_dispute(
    result: schemas.DisputeTransitionResponse | schemas.Error,
    data: schemas.DisputeTransitionReq,
    account_token: str,
    dispute_token: str,
) -> schemas.DisputeTransitionResponse | schemas.Error:
    """Update account dispute

    Update the amount or status of a dispute on a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/documents",
    response_map={200: schemas.AccountDocumentsResponse, default: schemas.Error},
)
def get_account_documents(
    result: schemas.AccountDocumentsResponse | schemas.Error, account_token: str
) -> schemas.AccountDocumentsResponse | schemas.Error:
    """List documents

    Retrieve an array of documents on a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/documents/{document_type}",
    response_map={200: schemas.AccountDocumentResponse, default: schemas.Error},
)
def get_document_by_account_and_type(
    result: schemas.AccountDocumentResponse | schemas.Error,
    account_token: str,
    document_type: schemas.AccountAndDocumentAssetType,
) -> schemas.AccountDocumentResponse | schemas.Error:
    """Retrieve document

    Retrieve a specific type of document on a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/documents/{document_type}/history",
    response_map={200: schemas.AccountDocumentsPage, default: schemas.Error},
)
def get_document_history_by_account_and_type(
    result: schemas.AccountDocumentsPage | schemas.Error,
    account_token: str,
    document_type: schemas.AccountAndDocumentAssetType,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AccountDocumentsPage | schemas.Error:
    """Retrieve document history

    Retrieve the history of a specific type of document on a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/fees",
    response_map={200: schemas.AccountFeePage, default: schemas.Error},
)
def get_fees_by_account(
    result: schemas.AccountFeePage | schemas.Error,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
) -> schemas.AccountFeePage | schemas.Error:
    """List account fees

        Retrieve an array of fees for a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/fees",
    response_map={201: schemas.AccountFeeResponse, default: schemas.Error},
)
def create_fee(
    result: schemas.AccountFeeResponse | schemas.Error,
    data: schemas.AccountFeeReq,
    account_token: str,
) -> schemas.AccountFeeResponse | schemas.Error:
    """Create fee for an account

    Create a fee for an existing credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/fees/{fee_token}",
    response_map={200: schemas.AccountFeeResponse, default: schemas.Error},
)
def retrieve_fee(
    result: schemas.AccountFeeResponse | schemas.Error,
    account_token: str,
    fee_token: str,
) -> schemas.AccountFeeResponse | schemas.Error:
    """Retrieve account fee

    Retrieve a fee for a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/journalentries",
    response_map={200: schemas.JournalEntriesPage, default: schemas.Error},
)
def list_account_journal_entries(
    result: schemas.Error | schemas.JournalEntriesPage,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    start_impact_time: typing.Optional[str] = None,
    end_impact_time: typing.Optional[str] = None,
    start_created_time: typing.Optional[str] = None,
    end_created_time: typing.Optional[str] = None,
    statuses: typing.Optional[list[str]] = None,
    detail_token: typing.Optional[str] = None,
    groups: typing.Optional[list[str]] = None,
    expand: typing.Optional[list[str]] = None,
    sort_by: typing.Optional[str] = None,
    card_tokens: typing.Optional[list[str]] = None,
    user_tokens: typing.Optional[list[str]] = None,
    types: typing.Optional[list[str]] = None,
) -> schemas.Error | schemas.JournalEntriesPage:
    """List account journal entries

        Retrieve an array of journal entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-api/object-expansion, object expansion>>.
    """
    return result


@client.get(
    "/accounts/{account_token}/journalentries/{journal_entry_token}",
    response_map={200: schemas.JournalEntry, default: schemas.Error},
)
def get_account_journal_entry(
    result: schemas.Error | schemas.JournalEntry,
    account_token: str,
    journal_entry_token: str,
) -> schemas.Error | schemas.JournalEntry:
    """Retrieve account journal entry

    Retrieve a journal entry for a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/ledgerentries",
    response_map={200: schemas.LedgerEntriesPage, default: schemas.Error},
)
def list_account_ledger_entries(
    result: schemas.Error | schemas.LedgerEntriesPage,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    statuses: typing.Optional[list[str]] = None,
    description: typing.Optional[str] = None,
    detail_token: typing.Optional[str] = None,
    groups: typing.Optional[list[str]] = None,
    amount: typing.Optional[float] = None,
    expand: typing.Optional[list[str]] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.LedgerEntriesPage:
    """List account ledger entries

        Retrieve an array of ledger entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-api/object-expansion, object expansion>>.

        .. deprecated::
            This operation is deprecated and may be removed in a future version.
    """
    return result


@client.get(
    "/accounts/{account_token}/ledgerentries/{ledger_entry_token}",
    response_map={200: schemas.LedgerEntry, default: schemas.Error},
)
def get_account_ledger_entry(
    result: schemas.Error | schemas.LedgerEntry,
    account_token: str,
    ledger_entry_token: str,
) -> schemas.Error | schemas.LedgerEntry:
    """Retrieve account ledger entry

    Retrieve a ledger entry for a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/payments",
    response_map={200: schemas.PaymentsPage, default: schemas.Error},
)
def list_payments(
    result: schemas.Error | schemas.PaymentsPage,
    account_token: str,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    statuses: typing.Optional[list[schemas.PaymentStatus]] = None,
) -> schemas.Error | schemas.PaymentsPage:
    """List account payments

        Retrieve an array of payments on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/payments",
    response_map={201: schemas.PaymentDetailResponse, default: schemas.Error},
)
def create_payment(
    result: schemas.Error | schemas.PaymentDetailResponse,
    data: schemas.PaymentCreateReq,
    account_token: str,
) -> schemas.Error | schemas.PaymentDetailResponse:
    """Create account payment

    Create a new payment to apply toward a credit account's balance.
    """
    return result


@client.get(
    "/accounts/{account_token}/payments/{payment_token}",
    response_map={200: schemas.PaymentDetailResponse, default: schemas.Error},
)
def retrieve_payment(
    result: schemas.Error | schemas.PaymentDetailResponse,
    account_token: str,
    payment_token: str,
) -> schemas.Error | schemas.PaymentDetailResponse:
    """Retrieve account payment

    Retrieve a payment for a credit account.
    """
    return result


@client.post(
    "/accounts/{account_token}/payments/{payment_token}/releasehold",
    response_map={200: schemas.PaymentDetailResponse, default: schemas.Error},
)
def release_payment_hold(
    result: schemas.Error | schemas.PaymentDetailResponse,
    data: None,
    account_token: str,
    payment_token: str,
) -> schemas.Error | schemas.PaymentDetailResponse:
    """Release payment hold

    Manually release a payment hold on a credit account.
    """
    return result


@client.post(
    "/accounts/{account_token}/payments/{payment_token}/transitions",
    response_map={201: schemas.PaymentTransitionResponse, default: schemas.Error},
)
def transition_payment(
    result: schemas.Error | schemas.PaymentTransitionResponse,
    data: schemas.PaymentTransitionReq,
    account_token: str,
    payment_token: str,
) -> schemas.Error | schemas.PaymentTransitionResponse:
    """Transition account payment status

    Transition a credit account payment's status to a new status.
    """
    return result


@client.get(
    "/accounts/{account_token}/paymentschedules",
    response_map={200: schemas.PaymentSchedulePage, default: schemas.Error},
)
def retrieve_payment_schedules(
    result: schemas.Error | schemas.PaymentSchedulePage,
    account_token: str,
    statuses: typing.Optional[list[schemas.PaymentScheduleStatus]] = None,
    frequency: typing.Optional[list[schemas.PaymentScheduleFrequency]] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PaymentSchedulePage:
    """List payment schedules

        Retrieve an array of payment schedules on a specific credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/paymentschedules",
    response_map={201: schemas.PaymentScheduleResponse, default: schemas.Error},
)
def create_payment_schedule(
    result: schemas.Error | schemas.PaymentScheduleResponse,
    data: schemas.PaymentScheduleCreateReq,
    account_token: str,
) -> schemas.Error | schemas.PaymentScheduleResponse:
    """Create payment schedule

    Create a new payment schedule, either one-time or recurring.
    """
    return result


@client.get(
    "/accounts/{account_token}/paymentschedules/{payment_schedule_token}",
    response_map={200: schemas.PaymentScheduleResponse, default: schemas.Error},
)
def retrieve_payment_schedule(
    result: schemas.Error | schemas.PaymentScheduleResponse,
    account_token: str,
    payment_schedule_token: str,
) -> schemas.Error | schemas.PaymentScheduleResponse:
    """Retrieve payment schedule

    Retrieve a single payment schedule on a specific credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/paymentschedules/{payment_schedule_token}/transitions",
    response_map={200: schemas.PaymentScheduleTransitionPage, default: schemas.Error},
)
def retrieve_payment_schedule_transitions(
    result: schemas.Error | schemas.PaymentScheduleTransitionPage,
    account_token: str,
    payment_schedule_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PaymentScheduleTransitionPage:
    """Retrieve payment schedule transitions

    Retrieve an array of payment schedule transitions on a specific credit account.
    """
    return result


@client.post(
    "/accounts/{account_token}/paymentschedules/{payment_schedule_token}/transitions",
    response_map={
        201: schemas.PaymentScheduleTransitionResponse,
        default: schemas.Error,
    },
)
def create_payment_schedule_transition(
    result: schemas.Error | schemas.PaymentScheduleTransitionResponse,
    data: schemas.PaymentScheduleTransitionCreateReq,
    account_token: str,
    payment_schedule_token: str,
) -> schemas.Error | schemas.PaymentScheduleTransitionResponse:
    """Create payment schedule transition

    Transition a payment schedule to a new status.
    """
    return result


@client.get(
    "/accounts/{account_token}/paymentschedules/{payment_schedule_token}/transitions/{token}",
    response_map={
        200: schemas.PaymentScheduleTransitionResponse,
        default: schemas.Error,
    },
)
def retrieve_payment_schedule_transition(
    result: schemas.Error | schemas.PaymentScheduleTransitionResponse,
    account_token: str,
    payment_schedule_token: str,
    token: str,
) -> schemas.Error | schemas.PaymentScheduleTransitionResponse:
    """Retrieve payment schedule transition

    Retrieve a single payment schedule transition on a specific credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/periodicfeeschedules",
    response_map={200: schemas.PeriodicFeeSchedulePage, default: schemas.Error},
)
def get_periodic_fee_schedules(
    result: schemas.Error | schemas.PeriodicFeeSchedulePage,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
) -> schemas.Error | schemas.PeriodicFeeSchedulePage:
    """Get all active and upcoming periodic fee schedules of an account

    Get all active and upcoming periodic fee schedules of an account
    """
    return result


@client.get(
    "/accounts/{account_token}/refunds",
    response_map={200: schemas.RefundsPage, default: schemas.Error},
)
def list_refunds(
    result: schemas.Error | schemas.RefundsPage,
    account_token: str,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    statuses: typing.Optional[list[schemas.RefundStatus]] = None,
) -> schemas.Error | schemas.RefundsPage:
    """List account refunds

        Use the `/credit/accounts/{account_token}/refunds` endpoint to retrieve an array of refunds on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/accounts/{account_token}/refunds",
    response_map={201: schemas.RefundResponse, default: schemas.Error},
)
def create_refund(
    result: schemas.Error | schemas.RefundResponse,
    data: schemas.RefundCreateRequest,
    account_token: str,
) -> schemas.Error | schemas.RefundResponse:
    """Create refund

    Create a new refund, which you can issue to the account holder if their credit account balance is negative.
    """
    return result


@client.get(
    "/accounts/{account_token}/refunds/{refund_token}",
    response_map={200: schemas.RefundResponse, default: schemas.Error},
)
def retrieve_refund(
    result: schemas.Error | schemas.RefundResponse,
    account_token: str,
    refund_token: str,
) -> schemas.Error | schemas.RefundResponse:
    """Retrieve account refund

    Use the `/accounts/{account_token}/refunds/{refund_token}` endpoint to retrieve a refund.
    """
    return result


@client.get(
    "/accounts/{account_token}/refunds/{refund_token}/transitions",
    response_map={200: schemas.RefundTransitionsPage, default: schemas.Error},
)
def retrieve_refund_transitions(
    result: schemas.Error | schemas.RefundTransitionsPage,
    account_token: str,
    refund_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.RefundTransitionsPage:
    """List transitions associated with a refund

    Retrieve a list of transitions associated with the refund.
    """
    return result


@client.post(
    "/accounts/{account_token}/refunds/{refund_token}/transitions",
    response_map={201: schemas.RefundResponse, default: schemas.Error},
)
def transition_refund(
    result: schemas.Error | schemas.RefundResponse,
    data: schemas.RefundTransitionRequest,
    account_token: str,
    refund_token: str,
) -> schemas.Error | schemas.RefundResponse:
    """Transition account refund status

    Use the `/accounts/{account_token}/refunds/{refund_token}/transitions` endpoint to transition a credit account refund's status to a new status.
    """
    return result


@client.post(
    "/accounts/{account_token}/rewards",
    response_map={201: schemas.RewardResponse, default: schemas.Error},
)
def create_reward(
    result: schemas.Error | schemas.RewardResponse,
    data: schemas.RewardCreateReq,
    account_token: str,
) -> schemas.Error | schemas.RewardResponse:
    """Create account reward

    Create a reward for an existing credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/signupbonusprogress",
    response_map={
        200: schemas.AccountSignupBonusProgressResponse,
        default: schemas.Error,
    },
)
def retrieve_signup_bonus_progress(
    result: schemas.AccountSignupBonusProgressResponse | schemas.Error,
    account_token: str,
) -> schemas.AccountSignupBonusProgressResponse | schemas.Error:
    """Retrieve account signup bonus progress.

    Retrieve the signup bonus progress, including the bonus amount and the remaining amount to be earned.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements",
    response_map={200: schemas.StatementSummaryPage, default: schemas.Error},
)
def get_statement_summaries_by_account(
    result: schemas.Error | schemas.StatementSummaryPage,
    account_token: str,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.StatementSummaryPage:
    """List account statement summaries

        Retrieve an array of statement summaries tied to a cardholder's account.

    The statement summary, which is a summary of account activity on a statement, provides account holders with a synopsis of activity that occurred on the account during a specified billing cycle.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    You can use optional query parameters to return a statement based on its exact opening or closing date, or a statement whose closing date falls within a range of dates.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/files",
    response_map={200: schemas.StatementFilePage, default: schemas.Error},
)
def get_statement_files_by_account(
    result: schemas.Error | schemas.StatementFilePage,
    account_token: str,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.StatementFilePage:
    """List files for an account

    Retrieve an array of statement files for a specific credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}",
    response_map={200: schemas.StatementSummary, default: schemas.Error},
)
def retrieve_statement_summary(
    result: schemas.Error | schemas.StatementSummary,
    account_token: str,
    statement_summary_token: str,
) -> schemas.Error | schemas.StatementSummary:
    """Retrieve account statement summary

    Retrieve a statement summary for a credit account.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/files",
    response_map={200: schemas.StatementFilePage, default: schemas.Error},
)
def retrieve_statement_files(
    result: schemas.Error | schemas.StatementFilePage,
    account_token: str,
    statement_summary_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
) -> schemas.Error | schemas.StatementFilePage:
    """List files for a statement summary

    Retrieve an array of statement files for a specific statement summary.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/interestcharges",
    response_map={200: schemas.StatementInterestChargesPage, default: schemas.Error},
)
def retrieve_statement_interest_charges(
    result: schemas.Error | schemas.StatementInterestChargesPage,
    account_token: str,
    statement_summary_token: str,
) -> schemas.Error | schemas.StatementInterestChargesPage:
    """Retrieve account statement interest charges

    Retrieve the interest charges on a credit account's statement summary.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/journalentries",
    response_map={200: schemas.JournalEntriesPage, default: schemas.Error},
)
def list_statement_journal_entries(
    result: schemas.Error | schemas.JournalEntriesPage,
    account_token: str,
    statement_summary_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    expand: typing.Optional[list[str]] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.JournalEntriesPage:
    """List account statement journal entries

        Retrieve an array of journal entries on a credit account's statement summary.

    This endpoint supports <</core-api/sorting-and-pagination, sorting>>.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/ledgerentries",
)
def list_statement_ledger_entries(
    result: schemas.ListStatementLedgerEntries200Response,
    account_token: str,
    statement_summary_token: str,
    expand: typing.Optional[list[str]] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.ListStatementLedgerEntries200Response:
    """List account statement ledger entries

        [IMPORTANT]
    This feature is being deprecated and replaced by statement journal entries.
    To list statement journal entries, see <</core-api/credit-account-journal-entries#listStatementJournalEntries, List account statement journal entries>>.

    Retrieve an array of ledger entries on a credit account's statement summary.

    This endpoint supports <</core-api/sorting-and-pagination, sorting>>.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/paymentinfo",
    response_map={200: schemas.StatementPaymentInfo, default: schemas.Error},
)
def retrieve_statement_payment_info(
    result: schemas.Error | schemas.StatementPaymentInfo,
    account_token: str,
    statement_summary_token: str,
) -> schemas.Error | schemas.StatementPaymentInfo:
    """Retrieve account statement payment information

    Retrieve the payment information on a credit account's statement summary.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/paymentreminders/",
    response_map={200: schemas.PaymentReminderPage, default: schemas.Error},
)
def get_payment_reminders_by_statement_summary(
    result: schemas.Error | schemas.PaymentReminderPage,
    account_token: str,
    statement_summary_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PaymentReminderPage:
    """List payment reminders by statement summary

    Retrieve an array of payment reminder details for a specific statement summary token.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/paymentreminders/{token}",
    response_map={200: schemas.PaymentReminderResponse, default: schemas.Error},
)
def get_payment_reminder(
    result: schemas.Error | schemas.PaymentReminderResponse,
    account_token: str,
    statement_summary_token: str,
    token: str,
) -> schemas.Error | schemas.PaymentReminderResponse:
    """Get payment reminder

    Retrieve a single payment reminder on a specific statement summary
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/rewards",
    response_map={200: schemas.StatementReward, default: schemas.Error},
)
def retrieve_statement_reward(
    result: schemas.Error | schemas.StatementReward,
    account_token: str,
    statement_summary_token: str,
) -> schemas.Error | schemas.StatementReward:
    """Retrieve account statement rewards

    Retrieve the rewards on a credit account's statement summary.
    """
    return result


@client.get(
    "/accounts/{account_token}/statements/{statement_summary_token}/yeartodate",
    response_map={200: schemas.YearToDate, default: schemas.Error},
)
def retrieve_year_to_date_for_statement_summary(
    result: schemas.Error | schemas.YearToDate,
    account_token: str,
    statement_summary_token: str,
) -> schemas.Error | schemas.YearToDate:
    """Retrieve account statement year-to-date totals

    Retrieve the year-to-date fee and interest totals on a credit account's statement summary.
    """
    return result


@client.get("/accounts/{account_token}/transactions")
def list_account_transactions(
    result: schemas.AccountTransactionPageResponse,
    account_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    status: typing.Optional[str] = None,
    card_token: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
) -> schemas.AccountTransactionPageResponse:
    """List account transactions

    Retrieve an array of transactions on a credit account.
    """
    return result


@client.get(
    "/accountusers/{user_token}",
    response_map={200: schemas.AccountUserResponse, default: schemas.Error},
)
def retrieve_account_user(
    result: schemas.AccountUserResponse | schemas.Error, user_token: str
) -> schemas.AccountUserResponse | schemas.Error:
    """Retrieve user

    Retrieve a user's account information.
    """
    return result


@client.get(
    "/admin/programs/funding",
    response_map={200: schemas.ProgramFundingPage, default: schemas.Error},
)
def get_program_fundings(
    result: schemas.Error | schemas.ProgramFundingPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    short_code: typing.Optional[str] = None,
) -> schemas.Error | schemas.ProgramFundingPage:
    """List program fundings

    Retrieve an array of program funding entries.
    """
    return result


@client.post(
    "/admin/replayfailedstatements",
    response_map={200: schemas.Success, default: schemas.Error},
)
def replay_failed_statements(
    result: schemas.Error | schemas.Success, data: None
) -> schemas.Error | schemas.Success:
    """Replays all failed statement from statement error processing table

    Replays all failed statement from statement error processing table
    """
    return result


@client.post(
    "/admin/replayfailedstatements/{short_code}",
    response_map={200: schemas.Success, default: schemas.Error},
)
def replay_failed_statements_by_short_code(
    result: schemas.Error | schemas.Success, data: None, short_code: str
) -> schemas.Error | schemas.Success:
    """Replays all failed statements by short code from statement error processing table

    Replays all failed statements by short code from statement error processing table
    """
    return result


@client.post(
    "/admin/schedulestatements",
    response_map={200: schemas.Success, default: schemas.Error},
)
def schedule_statements(
    result: schemas.Error | schemas.Success, data: None
) -> schemas.Error | schemas.Success:
    """Schedules statements for applicable accounts

    Schedules statements for applicable accounts
    """
    return result


@client.post(
    "/admin/{short_code}/replayfailedstatement/{account_token}",
    response_map={200: schemas.Success, default: schemas.Error},
)
def replay_single_failed_statement(
    result: schemas.Error | schemas.Success,
    data: None,
    short_code: str,
    account_token: str,
) -> schemas.Error | schemas.Success:
    """Replays single failed statement by short code  and account token from statement error processing table

    Creates and enables a feature flag for a specified program short code
    """
    return result


@client.post(
    "/admin/{short_code}/retryachpayments",
    response_map={201: schemas.RetryAchPaymentReq, default: schemas.Error},
)
def retry_ach_payment(
    result: schemas.Error | schemas.RetryAchPaymentReq,
    data: schemas.RetryAchPaymentReq,
    short_code: str,
) -> schemas.Error | schemas.RetryAchPaymentReq:
    """Create a new ACHO ACH transfer

    Create a new ACHO ACH transfer for payment who's current transfer has failed and is in ERROR state.
    """
    return result


@client.get("/authcontrols")
def get_authcontrols(
    result: schemas.AuthControlListResponse,
    card_product: typing.Optional[str] = None,
    user: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AuthControlListResponse:
    """Lists all global auth control exceptions for the program"""
    return result


@client.post("/authcontrols")
def post_authcontrols(
    result: schemas.AuthControlResponse, data: schemas.AuthControlRequest
) -> schemas.AuthControlResponse:
    """Creates an auth control exception"""
    return result


@client.get("/authcontrols/exemptmids")
def get_authcontrols_exemptmids(
    result: schemas.AuthControlExemptMidsListResponse,
    card_product: typing.Optional[str] = None,
    user: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AuthControlExemptMidsListResponse:
    """Lists all auth control exempted MIDs for the program"""
    return result


@client.post("/authcontrols/exemptmids")
def post_authcontrols_exemptmids(
    result: schemas.AuthControlExemptMidsResponse,
    data: schemas.AuthControlExemptMidsRequest,
) -> schemas.AuthControlExemptMidsResponse:
    """Creates an auth control for exempting MIDs"""
    return result


@client.get("/authcontrols/exemptmids/{token}")
def get_authcontrols_exemptmids_token(
    result: schemas.AuthControlExemptMidsResponse, token: str
) -> schemas.AuthControlExemptMidsResponse:
    """Returns a specific auth control exemptmids"""
    return result


@client.put("/authcontrols/exemptmids/{token}")
def put_authcontrols_exemptmids_token(
    result: None, data: schemas.AuthControlExemptMidsUpdateRequest, token: str
) -> None:
    """Updates the status an auth control exemptmids"""
    return result


@client.get("/authcontrols/{token}")
def get_authcontrols_token(
    result: schemas.AuthControlResponse, token: str, fields: typing.Optional[str] = None
) -> schemas.AuthControlResponse:
    """Returns a specific auth control exception"""
    return result


@client.put("/authcontrols/{token}")
def put_authcontrols_token(
    result: schemas.AuthControlResponse,
    data: schemas.AuthControlUpdateRequest,
    token: str,
) -> schemas.AuthControlResponse:
    """Updates an auth control exception"""
    return result


@client.get("/autoreloads")
def get_autoreloads(
    result: schemas.AutoReloadListResponse,
    card_product: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.AutoReloadListResponse:
    """Lists all auto reloads for the program"""
    return result


@client.post("/autoreloads")
def post_autoreloads(
    result: schemas.AutoReloadResponseModel, data: schemas.AutoReloadModel
) -> schemas.AutoReloadResponseModel:
    """Creates an auto reload object"""
    return result


@client.get("/autoreloads/{token}")
def get_autoreloads_token(
    result: schemas.AutoReloadResponseModel,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.AutoReloadResponseModel:
    """Returns a specific auto reload object"""
    return result


@client.put("/autoreloads/{token}")
def put_autoreloads_token(
    result: schemas.AutoReloadResponseModel,
    data: schemas.AutoReloadUpdateModel,
    token: str,
) -> schemas.AutoReloadResponseModel:
    """Updates a specific auto reload object"""
    return result


@client.get("/balances/account/{token}")
def get_account_balances_token(
    result: schemas.AccountBalanceResponse, token: str
) -> schemas.AccountBalanceResponse:
    """Returns account balance for an account

    balances/account/{token}
    """
    return result


@client.get("/balances/user/{token}")
def get_user_account_balances(
    result: schemas.UserAccountsBalanceResponse, token: str
) -> schemas.UserAccountsBalanceResponse:
    """Returns account balances for a cardholder

    /balances/user/{token}
    """
    return result


@client.get("/balances/{token}")
def get_balances_token(
    result: schemas.CardholderBalances, token: str
) -> schemas.CardholderBalances:
    """Returns account balances for a cardholder"""
    return result


@client.get("/banktransfers/ach")
def get_banktransfers_ach(
    result: schemas.BankTransferListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    funding_source_token: typing.Optional[str] = None,
    statuses: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    expand: typing.Optional[str] = None,
    funding_source_type: typing.Optional[str] = None,
) -> schemas.BankTransferListResponse:
    """Lists all bank transfers"""
    return result


@client.post("/banktransfers/ach")
def post_banktransfers_ach(
    result: schemas.BankTransferResponseModel, data: schemas.BankTransferRequestModel
) -> schemas.BankTransferResponseModel:
    """Creates an ACH bank transfer"""
    return result


@client.post("/banktransfers/ach/earlyfunds")
def post_apply_provisional_credit_to_bank_transfer(
    result: schemas.BankTransferResponseModel, data: schemas.EarlyFundsRequestModel
) -> schemas.BankTransferResponseModel:
    """Applies a provisional credit to a bank transfer"""
    return result


@client.get("/banktransfers/ach/transitions")
def get_banktransfers_ach_transitions(
    result: schemas.BankTransferTransitionListResponse,
    count: typing.Optional[int] = None,
    token: typing.Optional[str] = None,
    bank_transfer_token: typing.Optional[str] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    statuses: typing.Optional[str] = None,
) -> schemas.BankTransferTransitionListResponse:
    """Lists all bank transfer transitions"""
    return result


@client.post("/banktransfers/ach/transitions")
def post_banktransfers_ach_transitions(
    result: schemas.BankTransferTransitionResponseModel,
    data: schemas.BankTransferTransitionRequestModel,
) -> schemas.BankTransferTransitionResponseModel:
    """Creates an ACH bank transfer transition"""
    return result


@client.get("/banktransfers/ach/{token}")
def get_banktransfers_ach_token(
    result: schemas.BankTransferResponseModel, token: str
) -> schemas.BankTransferResponseModel:
    """Returns a bank transfer entry"""
    return result


@client.get("/bulkissuances")
def get_bulkissuances(
    result: schemas.BulkCardOrderListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.BulkCardOrderListResponse:
    """Lists all bulk issuance requests"""
    return result


@client.post("/bulkissuances")
def post_bulkissuances(
    result: schemas.BulkIssuanceResponse, data: schemas.BulkIssuanceRequest
) -> schemas.BulkIssuanceResponse:
    """Creates a bulk issuance request for cards"""
    return result


@client.get("/bulkissuances/{token}")
def get_bulkissuances_token(
    result: schemas.BulkIssuanceResponse, token: str
) -> schemas.BulkIssuanceResponse:
    """Returns a bulk issuance request"""
    return result


@client.get(
    "/bundles", response_map={200: schemas.BundleResponsePage, default: schemas.Error}
)
def list_bundles(
    result: schemas.BundleResponsePage | schemas.Error,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    status: typing.Optional[list[schemas.BundleResourceStatus]] = None,
) -> schemas.BundleResponsePage | schemas.Error:
    """List bundles

        Retrieve an array of bundles.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/bundles", response_map={201: schemas.BundleResponse, default: schemas.Error}
)
def create_bundle(
    result: schemas.BundleResponse | schemas.Error, data: schemas.BundleCreateReq
) -> schemas.BundleResponse | schemas.Error:
    """Create bundle

    Create a bundle.
    """
    return result


@client.get(
    "/bundles/{token}",
    response_map={200: schemas.BundleResponse, default: schemas.Error},
)
def retrieve_bundle(
    result: schemas.BundleResponse | schemas.Error,
    token: str,
    expand_objects: typing.Optional[list[schemas.PolicyType]] = None,
) -> schemas.BundleResponse | schemas.Error:
    """Retrieve bundle

    Retrieve a specific bundle.
    """
    return result


@client.put(
    "/bundles/{token}",
    response_map={200: schemas.BundleResponse, default: schemas.Error},
)
def update_bundle(
    result: schemas.BundleResponse | schemas.Error,
    data: schemas.BundleUpdateReq,
    token: str,
) -> schemas.BundleResponse | schemas.Error:
    """Update bundle

        Update a specific bundle that is not `ACTIVE` or `ARCHIVED`.
    Bundles are created in a `DRAFT` state, and are still modifiable at this point.
    Using the transitions endpoint, a bundle can be transitioned from `DRAFT`, to `ACTIVE`.
    Once a bundle is active, it cannot be modified.
    """
    return result


@client.post(
    "/bundles/{token}/clone",
    response_map={201: schemas.BundleResponse, default: schemas.Error},
)
def clone_bundle(
    result: schemas.BundleResponse | schemas.Error, data: None, token: str
) -> schemas.BundleResponse | schemas.Error:
    """Clone bundle

    Create a new bundle based on an existing bundle.
    """
    return result


@client.get(
    "/bundles/{token}/lineage",
    response_map={200: schemas.BundleResponsePage, default: schemas.Error},
)
def list_related_bundles(
    result: schemas.BundleResponsePage | schemas.Error,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    status: typing.Optional[list[schemas.BundleResourceStatus]] = None,
) -> schemas.BundleResponsePage | schemas.Error:
    """List related bundles

        Retrieve an array of related product bundles.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.put(
    "/bundles/{token}/promote",
    response_map={200: schemas.BundleResponse, default: schemas.Error},
)
def promote_bundle(
    result: schemas.BundleResponse | schemas.Error, data: None, token: str
) -> schemas.BundleResponse | schemas.Error:
    """Promote bundle

    Promote a specific bundle that replaces the current active bundle and activates the promoted bundle.
    """
    return result


@client.post(
    "/bundles/{token}/transitions",
    response_map={201: schemas.BundleTransitionResponse, default: schemas.Error},
)
def transition_bundle(
    result: schemas.BundleTransitionResponse | schemas.Error,
    data: schemas.BundleTransitionReq,
    token: str,
) -> schemas.BundleTransitionResponse | schemas.Error:
    """Transition a bundle

    Transition the status of a specific bundle.
    """
    return result


@client.get("/businesses")
def get_businesses(
    result: schemas.BusinessCardHolderListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    business_name_dba: typing.Optional[str] = None,
    business_name_legal: typing.Optional[str] = None,
    search_type: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.BusinessCardHolderListResponse:
    """Lists all businesses"""
    return result


@client.post("/businesses")
def post_businesses(
    result: schemas.BusinessCardHolderResponse, data: schemas.BusinessCardholder
) -> schemas.BusinessCardHolderResponse:
    """Creates a business"""
    return result


@client.post("/businesses/lookup")
def post_businesses_lookup(
    result: schemas.BusinessCardholder, data: schemas.DDARequest
) -> schemas.BusinessCardholder:
    """Returns a specific business"""
    return result


@client.post("/businesses/{business_token}/directors")
def post_businesses_token_directors(
    result: schemas.CardholderNoteResponseModel,
    data: schemas.BusinessDirectorRequestModel,
    business_token: str,
) -> schemas.CardholderNoteResponseModel:
    """Creates a BusinessDirector for a business"""
    return result


@client.get("/businesses/{business_token}/directors/{token}")
def get_business_director_token(
    result: schemas.BusinessDirectorRequestModel,
    business_token: str,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.BusinessDirectorRequestModel:
    """Returns a specific business director"""
    return result


@client.put("/businesses/{business_token}/directors/{token}")
def put_businesses_token_business_director_token(
    result: schemas.BusinessDirectorResponseModel,
    data: schemas.BusinessDirectorRequestModel,
    business_token: str,
    token: str,
) -> schemas.BusinessDirectorResponseModel:
    """Updates a specific business director for a business"""
    return result


@client.get("/businesses/{business_token}/directors/{token}/identifications")
def get_business_director_token_ssn(
    result: schemas.SsnResponseModel,
    business_token: str,
    token: str,
    full_ssn: typing.Optional[bool] = None,
) -> schemas.SsnResponseModel:
    """Returns a specific business director's SSN"""
    return result


@client.get("/businesses/{parent_token}/children")
def get_businesses_parenttoken_children(
    result: schemas.BusinessUserCardHolderListResponse,
    parent_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.BusinessUserCardHolderListResponse:
    """Lists all children of a parent business"""
    return result


@client.get("/businesses/{token}")
def get_businesses_token(
    result: schemas.BusinessCardHolderResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.BusinessCardHolderResponse:
    """Returns a specific business"""
    return result


@client.put("/businesses/{token}")
def put_businesses_token(
    result: schemas.BusinessCardholder,
    data: schemas.BusinessCardHolderUpdate,
    token: str,
) -> schemas.BusinessCardholder:
    """Updates a specific business"""
    return result


@client.get("/businesses/{token}/notes")
def get_businesses_token_notes(
    result: schemas.CardHolderNoteListResponse,
    token: str,
    start_index: typing.Optional[int] = None,
    count: typing.Optional[int] = None,
    created_by: typing.Optional[str] = None,
    created_by_user_role: typing.Optional[str] = None,
    include_private: typing.Optional[bool] = None,
    search_type: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CardHolderNoteListResponse:
    """Lists business notes"""
    return result


@client.post("/businesses/{token}/notes")
def post_businesses_token_notes(
    result: schemas.CardholderNoteResponseModel,
    data: schemas.CardholderNoteRequestModel,
    token: str,
) -> schemas.CardholderNoteResponseModel:
    """Creates a note for a business"""
    return result


@client.put("/businesses/{token}/notes/{notes_token}")
def put_businesses_token_notes_notestoken(
    result: schemas.CardholderNoteResponseModel,
    data: schemas.CardholderNoteUpdateRequestModel,
    token: str,
    notes_token: str,
) -> schemas.CardholderNoteResponseModel:
    """Updates a specific note for a business"""
    return result


@client.get("/businesses/{token}/ssn")
def get_businesses_token_ssn(
    result: schemas.SsnResponseModel, token: str, full_ssn: typing.Optional[bool] = None
) -> schemas.SsnResponseModel:
    """Returns a specific business proprietor's SSN"""
    return result


@client.post("/businesstransitions")
def post_businesstransitions(
    result: schemas.BusinessTransitionResponse, data: schemas.BusinessTransitionRequest
) -> schemas.BusinessTransitionResponse:
    """Creates a business transition"""
    return result


@client.get("/businesstransitions/business/{business_token}")
def get_businesstransitions_business_businesstoken(
    result: schemas.BusinessTransitionListResponse,
    business_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.BusinessTransitionListResponse:
    """Returns transitions for a given business"""
    return result


@client.get("/businesstransitions/{token}")
def get_businesstransitions_token(
    result: schemas.BusinessTransitionResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.BusinessTransitionResponse:
    """Returns a business transition"""
    return result


@client.get(
    "/cardgroups", response_map={200: schemas.CardGroupPage, default: schemas.Error}
)
def list_card_groups(
    result: schemas.CardGroupPage | schemas.Error,
    card_tokens: typing.Optional[list[str]] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
) -> schemas.CardGroupPage | schemas.Error:
    """List Card Groups

    Get a list of all card groups in the program
    """
    return result


@client.post(
    "/cardgroups", response_map={201: schemas.CardGroup, default: schemas.Error}
)
def create_card_group(
    result: schemas.CardGroup | schemas.Error, data: schemas.CardGroupReq
) -> schemas.CardGroup | schemas.Error:
    """Create Card Group

    Create a new card group object
    """
    return result


@client.get(
    "/cardgroups/{token}", response_map={200: schemas.CardGroup, default: schemas.Error}
)
def retrieve_card_group(
    result: schemas.CardGroup | schemas.Error, token: str
) -> schemas.CardGroup | schemas.Error:
    """Retrieve Card Group

    Retrieves the Card Group with the given token
    """
    return result


@client.get("/cardproducts")
def get_cardproducts(
    result: schemas.CardProductListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CardProductListResponse:
    """Lists all card products"""
    return result


@client.post("/cardproducts")
def post_cardproducts(
    result: schemas.CardProductResponse, data: schemas.CardProductRequest
) -> schemas.CardProductResponse:
    """Creates a card product"""
    return result


@client.get("/cardproducts/{token}")
def get_cardproducts_token(
    result: schemas.CardProductResponse, token: str
) -> schemas.CardProductResponse:
    """Returns a specific card product"""
    return result


@client.put("/cardproducts/{token}")
def put_cardproducts_token(
    result: schemas.CardProductResponse,
    data: schemas.CardProductUpdateModel,
    token: str,
) -> schemas.CardProductResponse:
    """Updates a specific card product"""
    return result


@client.get("/cards")
def get_cards(
    result: schemas.CardListResponse,
    last_four: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CardListResponse:
    """Lists cards by the last 4 digits"""
    return result


@client.post("/cards")
def post_cards(
    result: schemas.CardResponse,
    data: schemas.CardRequest,
    show_cvv_number: typing.Optional[bool] = None,
    show_pan: typing.Optional[bool] = None,
) -> schemas.CardResponse:
    """Creates a card"""
    return result


@client.get("/cards/barcode/{barcode}")
def get_cards_barcode_barcode(
    result: schemas.CardResponse, barcode: str, fields: typing.Optional[str] = None
) -> schemas.CardResponse:
    """Returns a card's metadata"""
    return result


@client.post("/cards/getbypan")
def post_cards_getbypan(
    result: schemas.PanResponse, data: schemas.PanRequest
) -> schemas.PanResponse:
    """Returns user and card tokens for the specified PAN"""
    return result


@client.get("/cards/user/{token}")
def get_cards_user_token(
    result: schemas.CardListResponse,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CardListResponse:
    """Lists all cards for a specific user"""
    return result


@client.get("/cards/{token}")
def get_cards_token(
    result: schemas.CardResponse,
    token: str,
    fields: typing.Optional[str] = None,
    expand: typing.Optional[str] = None,
) -> schemas.CardResponse:
    """Returns a specific card"""
    return result


@client.put("/cards/{token}")
def put_cards_token(
    result: schemas.CardResponse, data: schemas.CardUpdateRequest, token: str
) -> schemas.CardResponse:
    """Updates a specific card"""
    return result


@client.get("/cards/{token}/showpan")
def get_cards_token_showpan(
    result: schemas.CardResponse,
    token: str,
    fields: typing.Optional[str] = None,
    show_cvv_number: typing.Optional[bool] = None,
) -> schemas.CardResponse:
    """Returns a specific card - PAN visible"""
    return result


@client.get("/cards/{token}/stoporders")
def get_stop_orders(
    result: schemas.StopOrderListResponse,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
) -> schemas.StopOrderListResponse:
    """Lists all stop orders for a card"""
    return result


@client.post("/cards/{token}/stoporders")
def post_stop_orders(
    result: schemas.StopOrderResponse, data: schemas.StopOrderRequest, token: str
) -> schemas.StopOrderResponse:
    """Creates a stop order for a card transaction"""
    return result


@client.get("/cards/{token}/stoporders/{stop_order_token}")
def get_stop_order(
    result: schemas.StopOrderResponse, token: str, stop_order_token: str
) -> schemas.StopOrderResponse:
    """Retrieves a specific stop order"""
    return result


@client.put("/cards/{token}/stoporders/{stop_order_token}")
def put_stop_orders(
    result: schemas.StopOrderResponse,
    data: schemas.StopOrderUpdateRequest,
    token: str,
    stop_order_token: str,
) -> schemas.StopOrderResponse:
    """Updates a stop order by token"""
    return result


@client.get("/cards/{token}/transactions")
def get_card_transactions(
    result: schemas.TransactionModelListResponse,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    user_token: typing.Optional[str] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    is_recurring: typing.Optional[bool] = None,
) -> schemas.TransactionModelListResponse:
    """Returns transactions for a specific card"""
    return result


@client.post("/cardtransitions")
def post_cardtransitions(
    result: schemas.CardTransitionResponse, data: schemas.CardTransitionRequest
) -> schemas.CardTransitionResponse:
    """Creates a card transition object"""
    return result


@client.get("/cardtransitions/card/{token}")
def get_cardtransitions_card_token(
    result: schemas.CardTransitionListResponse,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CardTransitionListResponse:
    """Lists all card transitions"""
    return result


@client.get("/cardtransitions/{token}")
def get_cardtransitions_token(
    result: schemas.CardTransitionResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.CardTransitionResponse:
    """Returns a card transition object"""
    return result


@client.get("/chargebacks")
def get_chargebacks(
    result: schemas.ChargebackListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    network_reference_id: typing.Optional[str] = None,
    transaction_token: typing.Optional[str] = None,
    amount: typing.Optional[str] = None,
    states: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    network_case_id: typing.Optional[str] = None,
) -> schemas.ChargebackListResponse:
    """List all chargebacks"""
    return result


@client.post("/chargebacks")
def post_chargebacks(
    result: schemas.ChargebackResponse, data: schemas.ChargebackRequest
) -> schemas.ChargebackResponse:
    """Creates a chargeback"""
    return result


@client.post("/chargebacks/allocationacknowledgement")
def post_chargeback_allocation_acknowledgment(
    result: schemas.ChargebackResponse, data: schemas.ChargebackAllocationAckRequest
) -> schemas.ChargebackResponse:
    """Creates a chargeback allocation acknowledgement"""
    return result


@client.post("/chargebacks/transitions")
def post_chargebacks_transitions(
    result: schemas.ChargebackTransitionResponse,
    data: schemas.ChargebackTransitionRequest,
) -> schemas.ChargebackTransitionResponse:
    """Creates a chargeback transition"""
    return result


@client.get("/chargebacks/transitions/{token}")
def get_chargebacks_transitions_token(
    result: schemas.ChargebackTransitionResponse, token: str
) -> schemas.ChargebackTransitionResponse:
    """Returns a specific chargeback transition"""
    return result


@client.get("/chargebacks/{chargeback_token}/transitions")
def get_chargebacks_chargebacktoken_transitions(
    result: schemas.ChargebackTransitionListResponse,
    chargeback_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.ChargebackTransitionListResponse:
    """Lists all chargeback transitions that are related to a chargeback"""
    return result


@client.get("/chargebacks/{token}")
def get_chargebacks_token(
    result: schemas.ChargebackResponse, token: str
) -> schemas.ChargebackResponse:
    """Returns a specific chargeback"""
    return result


@client.put("/chargebacks/{token}")
def put_chargebacks_token(
    result: schemas.ChargebackResponse,
    data: schemas.ChargebackUpdateRequest,
    token: str,
) -> schemas.ChargebackResponse:
    """Updates chargeback data"""
    return result


@client.put("/chargebacks/{token}/grantprovisionalcredit")
def put_chargebacks_token_grantprovisionalcredit(
    result: schemas.ChargebackResponse, data: None, token: str
) -> schemas.ChargebackResponse:
    """Grants provisional credit"""
    return result


@client.put("/chargebacks/{token}/reverseprovisionalcredit")
def put_chargebacks_token_reverseprovisionalcredit(
    result: schemas.ChargebackResponse, data: None, token: str
) -> schemas.ChargebackResponse:
    """Reverses provisional credit"""
    return result


@client.get("/commandomodes")
def get_commandomodes(
    result: schemas.CommandoModeListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CommandoModeListResponse:
    """Lists all commando mode control sets"""
    return result


@client.get("/commandomodes/transitions/{token}")
def get_commandomodes_transitions_token(
    result: schemas.CommandoModeTransitionResponse, token: str
) -> schemas.CommandoModeTransitionResponse:
    """Returns a specific commando mode transition"""
    return result


@client.get("/commandomodes/{commandomode_token}/transitions")
def get_commandomodes_commandomodetoken_transitions(
    result: schemas.CommandoModeTransitionListResponse,
    commandomode_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CommandoModeTransitionListResponse:
    """Lists all commando mode transitions related to a commando mode control set"""
    return result


@client.get("/commandomodes/{token}")
def get_commandomodes_token(
    result: schemas.CommandoModeResponse, token: str
) -> schemas.CommandoModeResponse:
    """Returns a specific commando mode control set"""
    return result


@client.post("/depositaccounts")
def create_account(
    result: schemas.DirectDepositAccountResponse,
    data: schemas.DirectDepositAccountRequest,
) -> schemas.DirectDepositAccountResponse:
    """Creates new direct deposit account for cardholder."""
    return result


@client.get("/depositaccounts/account/{account_number}/user")
def get_user_for_direct_deposit_account(
    result: schemas.DirectDepositAccountResponse, account_number: str
) -> schemas.DirectDepositAccountResponse:
    """Get User for Plain Text Account Number"""
    return result


@client.post("/depositaccounts/transitions")
def create_transition(
    result: schemas.DirectDepositAccountTransitionResponse,
    data: schemas.DirectDepositAccountTransitionRequest,
) -> schemas.DirectDepositAccountTransitionResponse:
    """Creates new transition for a direct deposit account."""
    return result


@client.get("/depositaccounts/transitions/{token}")
def get_direct_deposit_account_transition(
    result: schemas.DirectDepositAccountTransitionResponse, token: str
) -> schemas.DirectDepositAccountTransitionResponse:
    """Get direct deposit account transition."""
    return result


@client.get("/depositaccounts/user/{token}")
def get_user_direct_deposit_accounts(
    result: schemas.DirectDepositAccountListResponse,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    state: typing.Optional[str] = None,
) -> schemas.DirectDepositAccountListResponse:
    """List all specific direct deposit accounts."""
    return result


@client.get("/depositaccounts/user/{token}/direct")
def get_deposit_account_user_token(result: None, token: str) -> None:
    """Get deposit account user token.

    .. deprecated::
        This operation is deprecated and may be removed in a future version.
    """
    return result


@client.get("/depositaccounts/{token}")
def get_direct_deposit_account(
    result: schemas.DirectDepositAccountResponse, token: str
) -> schemas.DirectDepositAccountResponse:
    """Get direct deposit account."""
    return result


@client.put("/depositaccounts/{token}")
def update(
    result: schemas.DirectDepositAccountResponse,
    data: schemas.DepositAccountUpdateRequest,
    token: str,
) -> schemas.DirectDepositAccountResponse:
    """Update direct deposit account.

    .. deprecated::
        This operation is deprecated and may be removed in a future version.
    """
    return result


@client.get("/depositaccounts/{token}/cdd")
def get_c_d_d_info(
    result: schemas.CustomerDueDiligenceResponse, token: str
) -> schemas.CustomerDueDiligenceResponse:
    """Get direct deposit account transition list for card holder."""
    return result


@client.put("/depositaccounts/{token}/cdd/{cddtoken}")
def update_c_d_d_info(
    result: schemas.CustomerDueDiligenceResponse,
    data: schemas.CustomerDueDiligenceUpdateRequest,
    token: str,
    cddtoken: str,
) -> schemas.CustomerDueDiligenceResponse:
    """Update CDD answers for Direct Deposit Account"""
    return result


@client.get("/depositaccounts/{user_token}/transitions")
def get_transition_list(
    result: schemas.DirectDepositAccountTransitionResponse,
    user_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.DirectDepositAccountTransitionResponse:
    """Get direct deposit account transition list for card holder."""
    return result


@client.post("/digitalwalletprovisionrequests/androidpay")
def post_digitalwalletprovisionrequests_androidpay(
    result: schemas.DigitalWalletAndroidPayProvisionResponse,
    data: schemas.DigitalWalletAndroidPayProvisionRequest,
) -> schemas.DigitalWalletAndroidPayProvisionResponse:
    """Create digital wallet token provisioning request for Google Wallet

        Use this endpoint to return card data for use in provisioning a digital wallet token into Google Wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby reducing your PCI compliance overhead.
    """
    return result


@client.post("/digitalwalletprovisionrequests/applepay")
def post_digitalwalletprovisionrequests_applepay(
    result: schemas.DigitalWalletApplePayProvisionResponse,
    data: schemas.DigitalWalletApplePayProvisionRequest,
) -> schemas.DigitalWalletApplePayProvisionResponse:
    """Create digital wallet token provisioning request for Apple Wallet

        Use this endpoint to return card data for use in provisioning a digital wallet token into Apple Wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby reducing your PCI compliance overhead.
    """
    return result


@client.post("/digitalwalletprovisionrequests/samsungpay")
def post_digitalwalletprovisionrequests_samsungpay(
    result: schemas.DigitalWalletSamsungPayProvisionResponse,
    data: schemas.DigitalWalletSamsungPayProvisionRequest,
) -> schemas.DigitalWalletSamsungPayProvisionResponse:
    """Create digital wallet token provisioning request for Samsung Wallet

        [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into Samsung Wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby reducing your PCI compliance overhead.
    """
    return result


@client.post("/digitalwalletprovisionrequests/xpay")
def post_digitalwalletprovisionrequests_x_pay(
    result: schemas.DigitalWalletXPayProvisionResponse,
    data: schemas.DigitalWalletXPayProvisionRequest,
) -> schemas.DigitalWalletXPayProvisionResponse:
    """Create digital wallet token provisioning request for XPay

        [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into an XPay digital wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby reducing your PCI compliance overhead.
    """
    return result


@client.delete(
    "/digitalwallets/aliasdirectory/visa/additionalAliases/{additional_alias_id}"
)
def delete_additional_alias_by_id(result: None, additional_alias_id: str) -> None:
    """Delete an additional Visa Alias

    Use this endpoint to delete an additional Visa Alias by its Visa Alias ID.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/aliases")
def create_alias(
    result: schemas.AdsCreateAliasResponse, data: schemas.AdsCreateAliasRequest
) -> schemas.AdsCreateAliasResponse:
    """Create a Visa Alias

    Use this endpoint to create a Visa Alias.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/aliases/aliasId")
def get_alias_id_by_value(
    result: schemas.GetAliasIdByValue200Response,
    data: schemas.GetAliasIdByValueApplicationJson,
) -> schemas.GetAliasIdByValue200Response:
    """Retrieve alias internal ID

    Use this endpoint to retrieve the internal ID associated with a Visa Alias.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/aliases/getByExternalId")
def get_alias_by_external_id(
    result: schemas.AdsGetByExternalIdResponse, data: schemas.AdsGetByExternalIdRequest
) -> schemas.AdsGetByExternalIdResponse:
    """Retrieve Visa Alias by external ID

    Use this endpoint to retrieve a Visa Alias by its external ID.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/aliases/inquiry")
def inquire_alias_availability(
    result: schemas.InquireAliasAvailability200Response,
    data: schemas.AdsAliasInquiryRequest,
) -> schemas.InquireAliasAvailability200Response:
    """Check for Visa Alias

        Use this endpoint to check for available Visa Aliases for alias resolution.
    One or more Visa Aliases may be available.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/aliases/resolve")
def resolve_alias(
    result: schemas.ResolveAlias200Response, data: schemas.AdsAliasResolveRequest
) -> schemas.ResolveAlias200Response:
    """Resolve a Visa Alias

    Retrieve information about a Visa Alias and all the associated payment credentials.
    """
    return result


@client.get("/digitalwallets/aliasdirectory/visa/aliases/{alias_id}")
def get_alias_by_id(
    result: schemas.AdsAliasResponse, alias_id: str
) -> schemas.AdsAliasResponse:
    """Retrieve Visa Alias by Visa Alias ID

    Use this endpoint to retrieve a Visa Alias by its Visa Alias ID.
    """
    return result


@client.put("/digitalwallets/aliasdirectory/visa/aliases/{alias_id}")
def update_alias_by_id(
    result: None, data: schemas.AdsUpdateAliasRequest, alias_id: str
) -> None:
    """Update Visa Alias by Visa Alias ID

    Use this endpoint to update a Visa Alias by its Visa Alias ID.
    """
    return result


@client.delete("/digitalwallets/aliasdirectory/visa/aliases/{alias_id}")
def delete_alias_by_id(result: None, alias_id: str) -> None:
    """Delete Visa Alias by Visa Alias ID

    Use this endpoint to delete a Visa Alias by Visa Alias ID.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/aliases/{alias_id}/additionalAlias")
def create_additional_aliases(
    result: schemas.AdsCreateAdditionalAliasResponse,
    data: schemas.AdsCreateAdditionalAliasesRequest,
    alias_id: str,
) -> schemas.AdsCreateAdditionalAliasResponse:
    """Create an additional Visa Alias

    Use this endpoint to create additional Visa Aliases associated with an existing main Visa Alias.
    """
    return result


@client.get("/digitalwallets/aliasdirectory/visa/aliases/{alias_id}/cards")
def get_cards_by_alias(
    result: schemas.AdsCardsResponse, alias_id: str
) -> schemas.AdsCardsResponse:
    """Retrieve a Visa Alias payment credentials

    Use this endpoint to retrieve a list of payment credentials associated with a Visa Alias.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/aliases/{alias_id}/cards")
def create_card_by_alias(
    result: schemas.AdsCreateCardDetailsResponse,
    data: schemas.AdsCardDetailsRequest,
    alias_id: str,
) -> schemas.AdsCreateCardDetailsResponse:
    """Create Visa Alias payment credential

    Use this endpoint to create a payment credential associated with a Visa Alias.
    """
    return result


@client.put("/digitalwallets/aliasdirectory/visa/aliases/{alias_id}/status")
def update_alias_status(
    result: None, data: schemas.UpdateAliasStatusApplicationJson, alias_id: str
) -> None:
    """Update alias status

    Use this endpoint to update the status of a Visa Alias.
    """
    return result


@client.get("/digitalwallets/aliasdirectory/visa/cards/{payment_credential_id}")
def get_card_by_card_token(
    result: schemas.AdsCardsResponse, payment_credential_id: str
) -> schemas.AdsCardsResponse:
    """Retrieve payment credential

    Use this endpoint to retrieve an existing payment credential.
    """
    return result


@client.put("/digitalwallets/aliasdirectory/visa/cards/{payment_credential_id}")
def update_payment_credential(
    result: None, data: schemas.AdsCardDetailsRequest, payment_credential_id: str
) -> None:
    """Update payment credential

    Use this endpoint to update an existing payment credential.
    """
    return result


@client.delete("/digitalwallets/aliasdirectory/visa/cards/{payment_credential_id}")
def delete_payment_credential(result: None, payment_credential_id: str) -> None:
    """Delete an existing payment credential

    Use this endpoint to delete an existing payment credential.
    """
    return result


@client.post("/digitalwallets/aliasdirectory/visa/reports")
def create_report(
    result: schemas.CreateReport200Response, data: schemas.AdsCreateReportRequest
) -> schemas.CreateReport200Response:
    """Create a report request

    Use this endpoint to create a new report request.
    """
    return result


@client.get("/digitalwallets/aliasdirectory/visa/reports/{report_id}")
def get_report_by_id(
    result: schemas.AdsGetReportStatusResponse, report_id: str
) -> schemas.AdsGetReportStatusResponse:
    """Retrieve report status by report ID

    Use this endpoint to retrieve the status of a report by its report ID.
    """
    return result


@client.get("/digitalwallets/aliasdirectory/visa/reports/{report_id}/file/{file_id}")
def get_file_by_report_and_file_id(
    result: schemas.GetFileByReportAndFileId200Response, report_id: str, file_id: str
) -> schemas.GetFileByReportAndFileId200Response:
    """Retrieve file by file ID and report ID

    Use this endpoint to retrieve a file by its file ID and report ID.
    """
    return result


@client.get("/digitalwallets/clicktopay/mastercard/checkeligibility")
def get_clicktopay_mastercard_checkeligibility(
    result: schemas.ClickToPayCheckEligibilityResponse,
    bin_prefix: str,
    include_asset: typing.Optional[bool] = None,
) -> schemas.ClickToPayCheckEligibilityResponse:
    """Check eligibility for Click to Pay for Mastercard

        Use this endpoint to check if a provided BIN prefix is eligible for Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.post("/digitalwallets/clicktopay/mastercard/enroll")
def post_clicktopay_mastercard_enroll(
    result: schemas.ClickToPayEnrollResponse, data: schemas.ClickToPayEnrollRequest
) -> schemas.ClickToPayEnrollResponse:
    """Enroll a card to Click to Pay for Mastercard

        Use this endpoint to enroll a card in Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.get("/digitalwallets/clicktopay/mastercard/status/{token}")
def get_clicktopay_mastercard_status_token(
    result: schemas.ClickToPayStatusResponse, token: str
) -> schemas.ClickToPayStatusResponse:
    """Retrieve Click to Pay for Mastercard enrollment status

        Use this endpoint to return the status of a specific Click to Pay for Mastercard request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.put("/digitalwallets/clicktopay/visa/cards")
def update_card_info(
    result: schemas.VisaClickToPayResponse,
    data: schemas.VisaClickToPayUpdateCardRequest,
) -> schemas.VisaClickToPayResponse:
    """Update card information for Click to Pay for Visa

        Use this endpoint to update card information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.delete("/digitalwallets/clicktopay/visa/cards/{card_token}")
def delete_card_info(
    result: schemas.VisaClickToPayResponse, card_token: str
) -> schemas.VisaClickToPayResponse:
    """Delete card information for Click to Pay for Visa

        Use this endpoint to delete card information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.post("/digitalwallets/clicktopay/visa/enroll")
def enroll_cardholder(
    result: schemas.VisaClickToPayResponse, data: schemas.VisaClickToPayEnrollRequest
) -> schemas.VisaClickToPayResponse:
    """Enroll a cardholder to Click to Pay for Visa

        Use this endpoint to enroll a new cardholder in Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.post("/digitalwallets/clicktopay/visa/enrollcards")
def enroll_card(
    result: schemas.VisaClickToPayResponse,
    data: schemas.VisaClickToPayEnrollCardsRequest,
) -> schemas.VisaClickToPayResponse:
    """Enroll a card to Click to Pay for Visa

        Use this endpoint to enroll a new card for an existing cardholder in Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.get("/digitalwallets/clicktopay/visa/getdata/{user_token}")
def get_user_data(
    result: schemas.VisaClickToPayGetUserDataResponse, user_token: str
) -> schemas.VisaClickToPayGetUserDataResponse:
    """Retrieve user data for Click to Pay for Visa

        Use this endpoint to get user data for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.get("/digitalwallets/clicktopay/visa/status/{request_trace_id}")
def get_status(
    result: schemas.VisaClickToPayStatusResponse, request_trace_id: str
) -> schemas.VisaClickToPayStatusResponse:
    """Retrieve Click to Pay for Visa request status

        Use this endpoint to return the status of a Click to Pay for Visa request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.put("/digitalwallets/clicktopay/visa/users")
def update_card_holder_info(
    result: schemas.VisaClickToPayResponse,
    data: schemas.VisaClickToPayUpdateCardholderRequest,
) -> schemas.VisaClickToPayResponse:
    """Update cardholder information for Click to Pay for Visa

        Use this endpoint to update cardholder information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.delete("/digitalwallets/clicktopay/visa/users")
def delete_card_holder_info(
    result: schemas.VisaClickToPayResponse,
) -> schemas.VisaClickToPayResponse:
    """Delete cardholder information for Click to Pay for Visa

        Use this endpoint to delete cardholder information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-wallets-and-tokenization/#_click_to_pay, Click to Pay>>.
    """
    return result


@client.post("/digitalwallets/postTokenizationAuthenticationDecision")
def post_tokenization_authentication_decision(
    result: schemas.PostTokenizationAuthenticationDecisionResponse,
    data: schemas.PostTokenizationAuthenticationDecisionRequest,
) -> schemas.PostTokenizationAuthenticationDecisionResponse:
    """Submit a post-tokenization authentication decision

        Use this endpoint to submit a post-tokenization authentication decision from the customer to Marqeta in a secure card on file scenario.
    Marqeta validates the request, stores it, and forwards the authentication decision to Mastercard MDES in real time.
    Marqeta then returns the MDES response back to the customer synchronously.
    This enables issuers to notify Mastercard Digital Enablement Service (MDES) of the cardholder's authentication outcome following tokenization, ensuring that the token requestor receives timely and accurate decisioning.
    """
    return result


@client.post(
    "/digitalwallets/wpp/applePayJWT",
    response_map={
        200: schemas.WebPushProvisioningApplePayJwtResponse,
        400: schemas.ErrorMessageFromWebPushProvisioningRequest,
        401: schemas.ErrorMessageFromWebPushProvisioningRequest,
        500: schemas.ErrorMessageFromWebPushProvisioningRequest,
    },
)
def generate_apple_pay_w_p_p_j_w_t(
    result: schemas.ErrorMessageFromWebPushProvisioningRequest
    | schemas.WebPushProvisioningApplePayJwtResponse,
    data: schemas.RequestForApplePayWppJwt,
) -> (
    schemas.ErrorMessageFromWebPushProvisioningRequest
    | schemas.WebPushProvisioningApplePayJwtResponse
):
    """Create request for Apple Wallet web push provisioning

    Use this endpoint to add a card to Apple Wallet via a web application.
    """
    return result


@client.post(
    "/digitalwallets/wpp/googlePayPushProvisioningNotification",
    response_map={
        400: schemas.ErrorMessageFromWebPushProvisioningRequest,
        401: schemas.ErrorMessageFromWebPushProvisioningRequest,
        500: schemas.ErrorMessageFromWebPushProvisioningRequest,
    },
)
def send_o_p_c_data_to_google_pay(
    result: schemas.ErrorMessageFromWebPushProvisioningRequest,
    data: schemas.SendingProvisioningDataToGooglePayBackendRequest,
) -> schemas.ErrorMessageFromWebPushProvisioningRequest:
    """Create request for Google Wallet web push provisioning

        Use this endpoint to add a card to Google Wallet via a web application.

    This endpoint does not return a payload in response to a request.
    Instead, a successful call will return a response code only.
    """
    return result


@client.post(
    "/digitalwallets/wpp/parameters",
    response_map={
        200: schemas.WebPushProvisioning,
        400: schemas.ErrorMessageFromWebPushProvisioningRequest,
        401: schemas.ErrorMessageFromWebPushProvisioningRequest,
        500: schemas.ErrorMessageFromWebPushProvisioningRequest,
    },
)
def get_w_p_p_parameters(
    result: schemas.ErrorMessageFromWebPushProvisioningRequest
    | schemas.WebPushProvisioning,
    data: schemas.RequestForWppParameters,
) -> schemas.ErrorMessageFromWebPushProvisioningRequest | schemas.WebPushProvisioning:
    """API to query for the web push provisioning related parameters, such as: google piaid/integrator_id, apple partnerId, apple Card Template Identifier"""
    return result


@client.get("/digitalwallettokens")
def get_digitalwallettokens(
    result: schemas.DigitalWalletTokenListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    pan_reference_id: typing.Optional[str] = None,
    token_reference_id: typing.Optional[str] = None,
    correlation_id: typing.Optional[str] = None,
    token_type: typing.Optional[str] = None,
    token_requestor_name: typing.Optional[str] = None,
    state: typing.Optional[str] = None,
    embed: typing.Optional[str] = None,
) -> schemas.DigitalWalletTokenListResponse:
    """List digital wallet tokens

    Use this endpoint to retrieve a list of digital wallet tokens.
    """
    return result


@client.get("/digitalwallettokens/card/{card_token}")
def get_digitalwallettokens_card_cardtoken(
    result: schemas.DigitalWalletTokenListResponse,
    card_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.DigitalWalletTokenListResponse:
    """List digital wallet tokens for card

        Use this endpoint to return an array of all digital wallet tokens for a particular card.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.get("/digitalwallettokens/{token}")
def get_digitalwallettokens_token(
    result: schemas.DigitalWalletToken, token: str
) -> schemas.DigitalWalletToken:
    """Retrieve digital wallet token

    Use this endpoint to retrieve a specific digital wallet token.
    """
    return result


@client.get("/digitalwallettokens/{token}/showtokenpan")
def get_digitalwallettokens_token_showtokenpan(
    result: schemas.DigitalWalletToken, token: str
) -> schemas.DigitalWalletToken:
    """Retrieve digital wallet token PAN

        Use this endpoint to retrieve a digital wallet token with the entire primary account number (PAN) displayed.
    The PAN returned is of the digital wallet token and not of the card.
    (For security reasons, the PAN is not fully visible on the digital wallet token returned by `GET` `/digitalwallettokens/{token}`.)

    [WARNING]
    Sending a request to this endpoint requires PCI DSS compliance.
    You must comply with PCI DSS data security requirements if you want to store, transmit, or process sensitive card data such as the cardholder's primary account number (PAN), personal identification number (PIN), and card expiration date.
    """
    return result


@client.post("/digitalwallettokentransitions")
def post_digitalwallettokentransitions(
    result: schemas.DigitalWalletTokenTransitionResponse,
    data: schemas.DigitalWalletTokenTransitionRequest,
) -> schemas.DigitalWalletTokenTransitionResponse:
    """Create digital wallet token transition

    Use this endpoint to transition a digital wallet token from one state to another.
    """
    return result


@client.get("/digitalwallettokentransitions/digitalwallettoken/{token}")
def get_digitalwallettokentransitions_digitalwallettoken_token(
    result: schemas.DigitalWalletTokenTransitionListResponse,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.DigitalWalletTokenTransitionListResponse:
    """List transitions for digital wallet token

        Use this endpoint to return an array of all transitions for a particular digital wallet token.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-pagination, pagination>>, and <</core-api/sorting-and-pagination, sorting>>.
    """
    return result


@client.get("/digitalwallettokentransitions/{token}")
def get_digitalwallettokentransitions_token(
    result: schemas.DigitalWalletTokenTransitionResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.DigitalWalletTokenTransitionResponse:
    """Retrieve digital wallet token transition

        Use this endpoint to retrieve a specific digital wallet token transition.

    This endpoint supports <</core-api/field-filtering, field filtering>>.
    """
    return result


@client.get("/directdeposits")
def get_directdeposits(
    result: schemas.DirectDepositListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    reversed_after_grace_period: typing.Optional[bool] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    direct_deposit_state: typing.Optional[str] = None,
    start_settlement_date: typing.Optional[str] = None,
    end_settlement_date: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.DirectDepositListResponse:
    """Lists all direct deposits"""
    return result


@client.get("/directdeposits/accounts/{user_or_business_token}")
def get_directdeposits_accounts_userorbusinesstoken(
    result: schemas.DepositAccountResponse, user_or_business_token: str
) -> schemas.DepositAccountResponse:
    """Returns an account and routing number which can be used for direct deposit

    .. deprecated::
        This operation is deprecated and may be removed in a future version.
    """
    return result


@client.put("/directdeposits/accounts/{user_or_business_token}")
def put_directdeposits_accounts_userorbusinesstoken(
    result: schemas.DepositAccountResponse,
    data: schemas.DepositAccountUpdateRequest,
    user_or_business_token: str,
) -> schemas.DepositAccountResponse:
    """Updates a specific direct deposit account

    .. deprecated::
        This operation is deprecated and may be removed in a future version.
    """
    return result


@client.get("/directdeposits/transitions")
def get_directdeposits_transitions(
    result: schemas.DirectDepositTransitionListResponse,
    count: typing.Optional[int] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    direct_deposit_token: typing.Optional[str] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    states: typing.Optional[str] = None,
) -> schemas.DirectDepositTransitionListResponse:
    """Returns a list of direct deposit transitions"""
    return result


@client.post("/directdeposits/transitions")
def post_directdeposits_transitions(
    result: schemas.DirectDepositTransitionResponse,
    data: schemas.DirectDepositTransitionRequest,
) -> schemas.DirectDepositTransitionResponse:
    """Creates a direct deposit transition"""
    return result


@client.get("/directdeposits/transitions/{token}")
def get_directdeposits_transitions_token(
    result: schemas.DirectDepositTransitionResponse, token: str
) -> schemas.DirectDepositTransitionResponse:
    """Returns a direct deposit transition"""
    return result


@client.get("/directdeposits/{token}")
def get_directdeposits_token(
    result: schemas.DepositDepositResponse, token: str
) -> schemas.DepositDepositResponse:
    """Returns a direct deposit entry"""
    return result


@client.post("/feecharges")
def post_fee_charge(
    result: schemas.FeeTransferResponse, data: schemas.FeeTransferRequest
) -> schemas.FeeTransferResponse:
    """Creates a fee charge"""
    return result


@client.post("/feecharges/realtime")
def post_real_time_fee_charge(
    result: schemas.FeeTransferResponse, data: schemas.RealtimeFeeTransferRequest
) -> schemas.FeeTransferResponse:
    """Creates a realTime fee charge"""
    return result


@client.get("/feecharges/{token}")
def get_fee_charge_token(
    result: schemas.FeeTransferResponse, token: str
) -> schemas.FeeTransferResponse:
    """Returns a fee charge"""
    return result


@client.post(
    "/feedback/fraud",
    response_map={
        201: schemas.FraudFeedbackResponse,
        400: schemas.BadRequestError,
        401: schemas.UnauthorizedError,
        403: schemas.ForbiddenError,
        500: schemas.InternalServerError,
    },
)
def feedback_fraud(
    result: schemas.BadRequestError
    | schemas.ForbiddenError
    | schemas.FraudFeedbackResponse
    | schemas.InternalServerError
    | schemas.UnauthorizedError,
    data: schemas.FraudFeedbackRequest,
) -> (
    schemas.BadRequestError
    | schemas.ForbiddenError
    | schemas.FraudFeedbackResponse
    | schemas.InternalServerError
    | schemas.UnauthorizedError
):
    """Creates a fraud feedback

    This endpoint is to get a fraud feedback from the customer.
    """
    return result


@client.post("/feerefunds")
def post_fee_refunds(
    result: schemas.FeeRefundResponse, data: schemas.FeeRefundRequest
) -> schemas.FeeRefundResponse:
    """Creates a fee refund"""
    return result


@client.get("/fees")
def get_fees(
    result: schemas.FeeListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.FeeListResponse:
    """Lists all fees"""
    return result


@client.post("/fees")
def post_fees(
    result: schemas.FeeResponse, data: schemas.FeeRequest
) -> schemas.FeeResponse:
    """Creates a fee"""
    return result


@client.get("/fees/{token}")
def get_fees_token(result: schemas.FeeResponse, token: str) -> schemas.FeeResponse:
    """Returns a specific fee"""
    return result


@client.put("/fees/{token}")
def put_fees_token(
    result: schemas.FeeResponse, data: schemas.FeeUpdateRequest, token: str
) -> schemas.FeeResponse:
    """Updates a specific fee"""
    return result


@client.post("/fundingsources/ach")
def post_fundingsources_ach(
    result: schemas.AchResponseModel, data: schemas.AchModel
) -> schemas.AchResponseModel:
    """Registers an ACH funding source"""
    return result


@client.post("/fundingsources/ach/partner")
def post_fundingsources_ach_partner(
    result: schemas.AchResponseModel, data: schemas.AchPartnerRequestModel
) -> schemas.AchResponseModel:
    """Registers an ACH funding source through a partner"""
    return result


@client.get("/fundingsources/ach/partner/{funding_source_token}/balance")
def get_ach_partner_linked_funding_source_balance(
    result: schemas.LinkedAccountBalanceResponse, funding_source_token: str
) -> schemas.LinkedAccountBalanceResponse:
    """Retrieves a linked funding source balance from a partner"""
    return result


@client.get("/fundingsources/ach/{funding_source_token}")
def get_fundingsources_ach_fundingsourcetoken(
    result: schemas.AchResponseModel, funding_source_token: str
) -> schemas.AchResponseModel:
    """Returns a user ACH account"""
    return result


@client.put("/fundingsources/ach/{funding_source_token}")
def put_fundingsources_ach_fundingsourcetoken(
    result: schemas.AchResponseModel,
    data: schemas.AchVerificationModel,
    funding_source_token: str,
) -> schemas.AchResponseModel:
    """Verifies a bank account as a funding source"""
    return result


@client.get("/fundingsources/ach/{funding_source_token}/verificationamounts")
def get_fundingsources_ach_fundingsourcetoken_verificationamounts(
    result: schemas.AchVerificationModel, funding_source_token: str
) -> schemas.AchVerificationModel:
    """Returns the dollar amounts used to verify the ACH account"""
    return result


@client.post("/fundingsources/addresses")
def post_fundingsources_addresses(
    result: schemas.CardholderAddressResponse, data: schemas.CardHolderAddressModel
) -> schemas.CardholderAddressResponse:
    """Creates an account holder address for a funding source"""
    return result


@client.get("/fundingsources/addresses/business/{business_token}")
def get_fundingsources_addresses_business_businesstoken(
    result: schemas.CardholderAddressListResponse,
    business_token: str,
    fields: typing.Optional[str] = None,
) -> schemas.CardholderAddressListResponse:
    """Lists all addresses for a business"""
    return result


@client.get("/fundingsources/addresses/user/{user_token}")
def get_fundingsources_addresses_user_usertoken(
    result: schemas.CardholderAddressListResponse,
    user_token: str,
    fields: typing.Optional[str] = None,
) -> schemas.CardholderAddressListResponse:
    """Lists all addresses for a user"""
    return result


@client.get("/fundingsources/addresses/{funding_source_address_token}")
def get_fundingsources_addresses_fundingsourceaddresstoken(
    result: schemas.CardholderAddressResponse, funding_source_address_token: str
) -> schemas.CardholderAddressResponse:
    """Returns a user address for a funding source"""
    return result


@client.put("/fundingsources/addresses/{funding_source_address_token}")
def put_fundingsources_addresses_fundingsourceaddresstoken(
    result: schemas.CardholderAddressResponse,
    data: schemas.CardHolderAddressUpdateModel,
    funding_source_address_token: str,
) -> schemas.CardholderAddressResponse:
    """Updates the account holder address for a funding source"""
    return result


@client.get("/fundingsources/business/{business_token}")
def get_fundingsources_business_businesstoken(
    result: schemas.FundingAccountListResponse,
    business_token: str,
    type_: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
) -> schemas.FundingAccountListResponse:
    """Lists all funding sources for a business"""
    return result


@client.post("/fundingsources/paymentcard")
def post_fundingsources_paymentcard(
    result: schemas.PaymentCardResponseModel, data: schemas.TokenRequest
) -> schemas.PaymentCardResponseModel:
    """Registers a payment card funding source"""
    return result


@client.get("/fundingsources/paymentcard/{funding_source_token}")
def get_fundingsources_paymentcard_fundingsourcetoken(
    result: schemas.PaymentCardResponseModel, funding_source_token: str
) -> schemas.PaymentCardResponseModel:
    """Returns a specific payment card"""
    return result


@client.put("/fundingsources/paymentcard/{funding_source_token}")
def put_fundingsources_fundingsourcetoken(
    result: schemas.PaymentCardResponseModel,
    data: schemas.TokenUpdateRequest,
    funding_source_token: str,
) -> schemas.PaymentCardResponseModel:
    """Updates a specific payment card"""
    return result


@client.post("/fundingsources/program")
def post_fundingsources_program(
    result: schemas.ProgramFundingSourceResponse,
    data: schemas.ProgramFundingSourceRequest,
) -> schemas.ProgramFundingSourceResponse:
    """Creates a program funding source"""
    return result


@client.get("/fundingsources/program/ach")
def get_all_a_c_h_funding_sources(
    result: schemas.ACHListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    active: typing.Optional[bool] = None,
) -> schemas.ACHListResponse:
    """Returns a list of Program ACH funding sources"""
    return result


@client.post("/fundingsources/program/ach")
def post_fundingsources_program_ach(
    result: schemas.BaseAchResponseModel, data: schemas.BaseAchRequestModel
) -> schemas.BaseAchResponseModel:
    """Registers an ACH funding source for a program"""
    return result


@client.get("/fundingsources/program/{token}")
def get_fundingsources_program_token(
    result: schemas.ProgramFundingSourceResponse, token: str
) -> schemas.ProgramFundingSourceResponse:
    """Returns a specific program funding source"""
    return result


@client.put("/fundingsources/program/{token}")
def put_fundingsources_program_token(
    result: schemas.ProgramFundingSourceResponse,
    data: schemas.ProgramFundingSourceUpdateRequest,
    token: str,
) -> schemas.ProgramFundingSourceResponse:
    """Updates a specific program funding source"""
    return result


@client.post("/fundingsources/programgateway")
def post_fundingsources_programgateway(
    result: schemas.GatewayProgramFundingSourceResponse,
    data: schemas.GatewayProgramFundingSourceRequest,
) -> schemas.GatewayProgramFundingSourceResponse:
    """Creates a gateway program funding source"""
    return result


@client.put("/fundingsources/programgateway/customheaders/{token}")
def put_fundingsources_programgateway_custom_header_token(
    result: schemas.GatewayProgramFundingSourceResponse,
    data: schemas.GatewayProgramCustomHeaderUpdateRequest,
    token: str,
) -> schemas.GatewayProgramFundingSourceResponse:
    """Updates a specific gateway program funding source Custom headers"""
    return result


@client.get("/fundingsources/programgateway/{token}")
def get_fundingsources_programgateway_token(
    result: schemas.GatewayProgramFundingSourceResponse, token: str
) -> schemas.GatewayProgramFundingSourceResponse:
    """Returns a gateway program funding source"""
    return result


@client.put("/fundingsources/programgateway/{token}")
def put_fundingsources_programgateway_token(
    result: schemas.GatewayProgramFundingSourceResponse,
    data: schemas.GatewayProgramFundingSourceUpdateRequest,
    token: str,
) -> schemas.GatewayProgramFundingSourceResponse:
    """Updates a specific gateway program funding source"""
    return result


@client.get("/fundingsources/user/{user_token}")
def get_fundingsources_user_usertoken(
    result: schemas.FundingAccountListResponse,
    user_token: str,
    type_: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
) -> schemas.FundingAccountListResponse:
    """Lists all funding sources for a user"""
    return result


@client.put("/fundingsources/{funding_source_token}/default")
def put_fundingsources_fundingsourcetoken_default(
    result: schemas.PaymentCardResponseModel, data: None, funding_source_token: str
) -> schemas.PaymentCardResponseModel:
    """Configures a default funding source"""
    return result


@client.post("/gpaorders")
def post_gpaorders(
    result: schemas.GpaResponse, data: schemas.GpaRequest
) -> schemas.GpaResponse:
    """Funds a user's GPA account"""
    return result


@client.get("/gpaorders/unloads")
def get_gpaorders_unloads(
    result: schemas.GPAUnloadListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    original_order_token: typing.Optional[str] = None,
) -> schemas.GPAUnloadListResponse:
    """Lists all GPA returns"""
    return result


@client.post("/gpaorders/unloads")
def post_gpaorders_unloads(
    result: schemas.GpaReturns, data: schemas.UnloadRequestModel
) -> schemas.GpaReturns:
    """Returns a GPA order"""
    return result


@client.get("/gpaorders/unloads/{unload_token}")
def get_gpaorders_unloads_unloadtoken(
    result: schemas.GpaReturns, unload_token: str
) -> schemas.GpaReturns:
    """Returns a specific GPA return"""
    return result


@client.get("/gpaorders/{token}")
def get_gpaorders_token(result: schemas.GpaResponse, token: str) -> schemas.GpaResponse:
    """Returns a GPA order"""
    return result


@client.get("/internal/binpools")
def get_all_pools(result: None) -> None:
    """Get all BIN pools

    Returns a list of all BIN pools
    """
    return result


@client.post("/internal/binpools")
def create_pool(result: None, data: schemas.BinPoolCreateRequest) -> None:
    """Create BIN pool

    Creates a new BIN pool
    """
    return result


@client.get("/internal/binpools/{token}")
def get_pool(result: None, token: str) -> None:
    """Get BIN pool by token

    Returns details of a specific BIN pool
    """
    return result


@client.put("/internal/binpools/{token}")
def update_pool(result: None, data: schemas.BinPoolUpdateRequest, token: str) -> None:
    """Update BIN pool

    Updates an existing BIN pool
    """
    return result


@client.delete("/internal/binpools/{token}")
def delete_pool(result: None, token: str) -> None:
    """Delete BIN pool

    Soft deletes a BIN pool by setting active=false
    """
    return result


@client.post("/kyc")
def post_kyc(
    result: schemas.KycResponse, data: schemas.KycRequest
) -> schemas.KycResponse:
    """Performs a KYC"""
    return result


@client.get("/kyc/business/{business_token}")
def get_kyc_business_businesstoken(
    result: schemas.KYCListResponse,
    business_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.KYCListResponse:
    """Lists all KYC results for a business"""
    return result


@client.get("/kyc/user/{user_token}")
def get_kyc_user_usertoken(
    result: schemas.KYCListResponse,
    user_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.KYCListResponse:
    """Lists all KYC results for a user"""
    return result


@client.get("/kyc/{token}")
def get_kyc_token(result: schemas.KycResponse, token: str) -> schemas.KycResponse:
    """Returns a specific KYC result"""
    return result


@client.get("/mccgroups")
def get_mccgroups(
    result: schemas.MCCGroupListResponse,
    mcc: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.MCCGroupListResponse:
    """Lists all MCC groups"""
    return result


@client.post("/mccgroups")
def post_mccgroups(
    result: schemas.MccGroupModel, data: schemas.MccGroupModel
) -> schemas.MccGroupModel:
    """Creates an MCC group"""
    return result


@client.get("/mccgroups/{token}")
def get_mccgroups_token(
    result: schemas.MccGroupModel, token: str
) -> schemas.MccGroupModel:
    """Returns a specific MCC group"""
    return result


@client.put("/mccgroups/{token}")
def put_mccgroups_token(
    result: schemas.MccGroupUpdateModel, data: schemas.MccGroupUpdateModel, token: str
) -> schemas.MccGroupUpdateModel:
    """Updates an MCC group"""
    return result


@client.get("/merchantgroups")
def get_merchant_groups(
    result: schemas.MerchantGroupListResponse,
    mid: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.MerchantGroupListResponse:
    """Lists all Merchant Groups"""
    return result


@client.post("/merchantgroups")
def post_merchant_group(
    result: schemas.MerchantGroupResponse, data: schemas.MerchantGroupRequest
) -> schemas.MerchantGroupResponse:
    """Creates a merchant group"""
    return result


@client.get("/merchantgroups/{token}")
def get_merchant_group(
    result: schemas.MerchantGroupResponse, token: str
) -> schemas.MerchantGroupResponse:
    """Returns a Merchant Group"""
    return result


@client.put("/merchantgroups/{token}")
def put_merchant_groups_token(
    result: schemas.MerchantGroupResponse,
    data: schemas.MerchantGroupUpdateRequest,
    token: str,
) -> schemas.MerchantGroupResponse:
    """Updates an Merchant Group"""
    return result


@client.get(
    "/migrations/accounts/{account_token}/finalize",
    response_map={200: schemas.FinalizeMigrationStatusResponse, default: schemas.Error},
)
def get_finalize_account_migration_status(
    result: schemas.Error | schemas.FinalizeMigrationStatusResponse, account_token: str
) -> schemas.Error | schemas.FinalizeMigrationStatusResponse:
    """Get finalize status

    Called to retrieve the finalize status of a migrated account

    """
    return result


@client.get(
    "/migrations/accounts/{account_token}/getaccountbalances",
    response_map={200: schemas.CalculatedBalanceResponse, default: schemas.Error},
)
def get_account_balances(
    result: schemas.CalculatedBalanceResponse | schemas.Error, account_token: str
) -> schemas.CalculatedBalanceResponse | schemas.Error:
    """Get the current balance and available credit for a credit account

    Retrieve the current balance, available credit for a credit account.
    """
    return result


@client.post(
    "/migrations/accounts/{account_token}/statements/{statement_summary_token}/files",
    response_map={200: schemas.MigrationResponse, default: schemas.Error},
)
def sync_statement_asset(
    result: schemas.Error | schemas.MigrationResponse,
    data: schemas.SyncStatementAssetReq,
    account_token: str,
    statement_summary_token: str,
) -> schemas.Error | schemas.MigrationResponse:
    """Sync statement asset

    Sync a statement asset to a migrated statement summary.
    """
    return result


@client.get(
    "/paymentsources",
    response_map={200: schemas.PaymentSourcePage, default: schemas.Error},
)
def list_payment_sources(
    result: schemas.Error | schemas.PaymentSourcePage,
    account_token: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
    statuses: typing.Optional[list[schemas.PaymentSourceStatusEnum]] = None,
) -> schemas.Error | schemas.PaymentSourcePage:
    """List payment sources

        Retrieve an array of payment sources.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/paymentsources",
    response_map={201: schemas.PaymentSourceResponse, default: schemas.Error},
)
def create_payment_source(
    result: schemas.Error | schemas.PaymentSourceResponse,
    data: schemas.PaymentSourceCreateReq,
) -> schemas.Error | schemas.PaymentSourceResponse:
    """Create payment source

    Create a payment source from which to make payments.
    """
    return result


@client.get(
    "/paymentsources/{token}",
    response_map={200: schemas.PaymentSourceResponse, default: schemas.Error},
)
def retrieve_payment_source(
    result: schemas.Error | schemas.PaymentSourceResponse, token: str
) -> schemas.Error | schemas.PaymentSourceResponse:
    """Retrieve payment source

    Retrieve a payment source.
    """
    return result


@client.put(
    "/paymentsources/{token}",
    response_map={200: schemas.PaymentSourceResponse, default: schemas.Error},
)
def update_payment_source(
    result: schemas.Error | schemas.PaymentSourceResponse,
    data: schemas.PaymentSourceUpdateReq,
    token: str,
) -> schemas.Error | schemas.PaymentSourceResponse:
    """Update payment source

    Update details of a payment source.
    """
    return result


@client.post("/peertransfers")
def post_peertransfers(
    result: schemas.PeerTransferResponse, data: schemas.PeerTransferRequest
) -> schemas.PeerTransferResponse:
    """Performs a peer transfer from one user to another"""
    return result


@client.get("/peertransfers/user/{user_or_business_token}")
def get_peertransfers_user_userorbusinesstoken(
    result: schemas.PeerTransferResponse,
    user_or_business_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
) -> schemas.PeerTransferResponse:
    """Returns all peer transfers for a user"""
    return result


@client.get("/peertransfers/user/{user_or_business_token}/recipient")
def get_peertransfers_user_userorbusinesstoken_recipient(
    result: schemas.PeerTransferResponse,
    user_or_business_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
) -> schemas.PeerTransferResponse:
    """Returns received peer transfers for a user"""
    return result


@client.get("/peertransfers/user/{user_or_business_token}/sender")
def get_peertransfers_user_userorbusinesstoken_sender(
    result: schemas.PeerTransferResponse,
    user_or_business_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
) -> schemas.PeerTransferResponse:
    """Returns sent peer transfers for a user"""
    return result


@client.get("/peertransfers/{token}")
def get_peertransfers_token(
    result: schemas.PeerTransferResponse, token: str
) -> schemas.PeerTransferResponse:
    """Returns details of a previous transfer"""
    return result


@client.get("/ping")
def get_ping(result: schemas.PingResponse) -> schemas.PingResponse:
    """Returns a heartbeat to the consumer

    Tests if the Marqeta server is available and responsive.
    """
    return result


@client.post("/ping")
def post_ping(
    result: schemas.EchoPingResponse, data: schemas.EchoPingRequest
) -> schemas.EchoPingResponse:
    """Echo test for sending payload to server"""
    return result


@client.put("/pins")
def put_pins(result: None, data: schemas.PinRequest) -> None:
    """Create or update PIN

        Creates or updates a personal identification number (PIN) for an existing card.
    Although cardholders might choose a four-, five-, or six-digit PIN if they set their PIN at an automated teller machine, they can only set a four-digit PIN using Marqeta's Set PIN widget or the create or update PIN endpoint (`PUT /pins`).
    Cardholders can update their PIN through the API regardless of its length, but the new PIN value they choose must contain four digits.

    If you want to manage a card's PIN, first create a new control token for the card by sending a `POST` request to `/pins/controltoken`, and then use that token to update the PIN.
    You must create a card before you can manage a PIN.

    Unless PIN reveal functionality has been enabled for your program, you cannot retrieve a PIN that has previously been created.
    If the PIN has been forgotten, you must either update the card's PIN or create a new card and PIN.

    If you have enabled PIN reveal functionality for your program, you can send a `POST` request to the `/pins/reveal` endpoint to retrieve an existing PIN.
    See <</core-api/pins#revealPins, Reveal PIN>> on this page for details.

    [WARNING]
    Sending a request to this endpoint requires PCI DSS compliance.
    You must comply with PCI DSS data security requirements if you want to store, transmit, or process sensitive card data such as the cardholder's primary account number (PAN), personal identification number (PIN), and card expiration date.
    """
    return result


@client.post("/pins/controltoken")
def post_pins_controltoken(
    result: schemas.ControlTokenResponse, data: schemas.ControlTokenRequest
) -> schemas.ControlTokenResponse:
    """Create PIN control token

        Creates a control token necessary when creating or updating a card's personal identification number (PIN).

    Creating, updating, or revealing a card's PIN is a two-step process.
    You must first create the control token that is required to create the PIN, and then you create, update, or reveal the PIN itself.

    The lifespan of the control token in a production environment is either five minutes or one hour from creation, depending on the token type.
    If multiple tokens are requested for a single card, only the most recent one is valid.
    Once redeemed, a token cannot be reused.
    """
    return result


@client.post("/pins/reveal")
def reveal_pins(result: None, data: schemas.PinRevealRequest) -> None:
    """Reveal PIN

        Reveals the personal identification number (PIN) of an existing, active card.
    Be aware that while a cardholder can only set a four-digit PIN using the Marqeta Set PIN widget or `PUT /pins` API, you may see a four-, five-, or six-digit PIN in cases where your cardholders have set a new PIN at an automated teller machine.

    [WARNING]
    Only use this endpoint to access a PIN in order to reveal it to its cardholder.
    Do not use this endpoint for the purpose of storing a PIN at any location.

    Sending a request to this endpoint requires PCI DSS compliance.
    You must comply with PCI DSS data security requirements if you want to store, transmit, or process sensitive card data such as the cardholder's primary account number (PAN), personal identification number (PIN), and card expiration date.

    If you want to update a card's PIN instead, send a `PUT` request to the `/pins` endpoint.
    See <</core-api/pins#putPins, Create or Update PIN>> on this page for details.

    Revealing a card's PIN is a two-step process.
    You must first create a new control token for the card by sending a `POST` request to `/pins/controltoken`, and then use that token to reveal the PIN.
    """
    return result


@client.get(
    "/policies/aprs", response_map={200: schemas.PolicyAprsPage, default: schemas.Error}
)
def get_apr_policies(
    result: schemas.Error | schemas.PolicyAprsPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PolicyAprsPage:
    """List APR policies

        Retrieve an array of existing APR policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/policies/aprs",
    response_map={201: schemas.PolicyAprResponse, default: schemas.Error},
)
def create_apr_policy(
    result: schemas.Error | schemas.PolicyAprResponse, data: schemas.PolicyAprCreateReq
) -> schemas.Error | schemas.PolicyAprResponse:
    """Create APR policy

    Create a new annual percentage rate (APR) policy.
    """
    return result


@client.get(
    "/policies/aprs/{token}",
    response_map={200: schemas.PolicyAprResponse, default: schemas.Error},
)
def get_apr_policy_by_token(
    result: schemas.Error | schemas.PolicyAprResponse, token: str
) -> schemas.Error | schemas.PolicyAprResponse:
    """Retrieve APR policy

        Retrieve a specific annual percentage rate (APR) policy.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.put(
    "/policies/aprs/{token}",
    response_map={200: schemas.PolicyAprResponse, default: schemas.Error},
)
def update_apr_policy_with_token(
    result: schemas.Error | schemas.PolicyAprResponse,
    data: schemas.PolicyAprUpdateReq,
    token: str,
) -> schemas.Error | schemas.PolicyAprResponse:
    """Update APR policy

    Update a specific APR policy.
    """
    return result


@client.post(
    "/policies/aprs/{token}/clone",
    response_map={201: schemas.PolicyAprResponse, default: schemas.Error},
)
def clone_apr_policy(
    result: schemas.Error | schemas.PolicyAprResponse, data: None, token: str
) -> schemas.Error | schemas.PolicyAprResponse:
    """Clone APR policy

    Create a new annual percentage rate (APR) policy based on an existing APR policy.
    """
    return result


@client.get(
    "/policies/aprs/{token}/schedule",
    response_map={200: schemas.PolicyAprsPage, default: schemas.Error},
)
def get_apr_policy_schedules_with_token(
    result: schemas.Error | schemas.PolicyAprsPage,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PolicyAprsPage:
    """List APR schedules

        Retrieve an array of the historic annual percentage rate (APR) schedules on a specific APR policy.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.get(
    "/policies/documents",
    response_map={200: schemas.PoliciesDocumentPage, default: schemas.Error},
)
def list_document_policies(
    result: schemas.Error | schemas.PoliciesDocumentPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PoliciesDocumentPage:
    """List document policies

        Retrieve an array of existing document policies.
    A document policy consists of all the pre- and post-application disclosures and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized values.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/policies/documents",
    response_map={201: schemas.PolicyDocumentResponse, default: schemas.Error},
)
def create_document_policy(
    result: schemas.Error | schemas.PolicyDocumentResponse,
    data: schemas.PolicyDocumentCreateReq,
) -> schemas.Error | schemas.PolicyDocumentResponse:
    """Create document policy

        Create a new document policy, which consists of all the pre- and post-application disclosures and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized values.
    """
    return result


@client.get(
    "/policies/documents/{token}",
    response_map={200: schemas.PolicyDocumentResponse, default: schemas.Error},
)
def retrieve_document_policy(
    result: schemas.Error | schemas.PolicyDocumentResponse, token: str
) -> schemas.Error | schemas.PolicyDocumentResponse:
    """Retrieve document policy

        Retrieve a specific document policy, which consists of all the pre- and post-application disclosures and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized values.
    """
    return result


@client.put(
    "/policies/documents/{token}",
    response_map={200: schemas.PolicyDocumentResponse, default: schemas.Error},
)
def update_document_policy(
    result: schemas.Error | schemas.PolicyDocumentResponse,
    data: schemas.PolicyDocumentUpdateReq,
    token: str,
) -> schemas.Error | schemas.PolicyDocumentResponse:
    """Update document policy

        Update a specific document policy, which consists of all the pre- and post-application disclosures and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized values.
    """
    return result


@client.post(
    "/policies/documents/{token}/clone",
    response_map={201: schemas.PolicyDocumentResponse, default: schemas.Error},
)
def clone_document_policy(
    result: schemas.Error | schemas.PolicyDocumentResponse, data: None, token: str
) -> schemas.Error | schemas.PolicyDocumentResponse:
    """Clone document policy

        Create a new document policy based on an existing document policy.
    A document policy consists of all the pre- and post-application disclosures and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized values.
    """
    return result


@client.get(
    "/policies/fees", response_map={200: schemas.PolicyFeesPage, default: schemas.Error}
)
def get_fee_policies(
    result: schemas.Error | schemas.PolicyFeesPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PolicyFeesPage:
    """List fee policies

        Retrieve an array of existing fee policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/policies/fees",
    response_map={201: schemas.PolicyFeeResponse, default: schemas.Error},
)
def create_fee_policy(
    result: schemas.Error | schemas.PolicyFeeResponse, data: schemas.PolicyFeeCreateReq
) -> schemas.Error | schemas.PolicyFeeResponse:
    """Create fee policy

    Create a new fee policy.
    """
    return result


@client.get(
    "/policies/fees/{token}",
    response_map={200: schemas.PolicyFeeResponse, default: schemas.Error},
)
def get_fee_policy_by_token(
    result: schemas.Error | schemas.PolicyFeeResponse, token: str
) -> schemas.Error | schemas.PolicyFeeResponse:
    """Retrieve fee policy

        Retrieve a specific fee policy.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.put(
    "/policies/fees/{token}",
    response_map={200: schemas.PolicyFeeResponse, default: schemas.Error},
)
def update_fee_policy_with_token(
    result: schemas.Error | schemas.PolicyFeeResponse,
    data: schemas.PolicyFeeUpdateReq,
    token: str,
) -> schemas.Error | schemas.PolicyFeeResponse:
    """Update fee policy

    Update a specific fee policy.
    """
    return result


@client.post(
    "/policies/fees/{token}/clone",
    response_map={201: schemas.PolicyFeeResponse, default: schemas.Error},
)
def clone_fee_policy(
    result: schemas.Error | schemas.PolicyFeeResponse, data: None, token: str
) -> schemas.Error | schemas.PolicyFeeResponse:
    """Clone fee policy

    Create a new fee policy based on an existing fee policy.
    """
    return result


@client.get(
    "/policies/products",
    response_map={200: schemas.PoliciesProductPage, default: schemas.Error},
)
def list_product_policies(
    result: schemas.Error | schemas.PoliciesProductPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PoliciesProductPage:
    """List credit product policies

        Retrieve an array of existing credit product policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/policies/products",
    response_map={201: schemas.PolicyProductResponse, default: schemas.Error},
)
def create_product_policy(
    result: schemas.Error | schemas.PolicyProductResponse,
    data: schemas.PolicyProductCreateReq,
) -> schemas.Error | schemas.PolicyProductResponse:
    """Create credit product policy

    Create a new credit product policy.
    """
    return result


@client.get(
    "/policies/products/{token}",
    response_map={200: schemas.PolicyProductResponse, default: schemas.Error},
)
def retrieve_product_policy(
    result: schemas.Error | schemas.PolicyProductResponse, token: str
) -> schemas.Error | schemas.PolicyProductResponse:
    """Retrieve credit product policy

    Retrieve a specific credit product policy.
    """
    return result


@client.put(
    "/policies/products/{token}",
    response_map={200: schemas.PolicyProductResponse, default: schemas.Error},
)
def update_product_policy(
    result: schemas.Error | schemas.PolicyProductResponse,
    data: schemas.PolicyProductUpdateReq,
    token: str,
) -> schemas.Error | schemas.PolicyProductResponse:
    """Update credit product policy

    Update a specific credit product policy.
    """
    return result


@client.post(
    "/policies/products/{token}/cardproducts",
    response_map={201: schemas.PolicyProductResponse, default: schemas.Error},
)
def add_card_product_to_product_policy(
    result: schemas.Error | schemas.PolicyProductResponse,
    data: schemas.PolicyProductAddCardProductReq,
    token: str,
) -> schemas.Error | schemas.PolicyProductResponse:
    """Add card product to credit product policy

    Add a card product to an existing credit product policy. This endpoint allows the caller to add a card product even if the bundle is ACTIVE.
    """
    return result


@client.post(
    "/policies/products/{token}/clone",
    response_map={201: schemas.PolicyProductResponse, default: schemas.Error},
)
def clone_product_policy(
    result: schemas.Error | schemas.PolicyProductResponse, data: None, token: str
) -> schemas.Error | schemas.PolicyProductResponse:
    """Clone credit product policy

    Create a new credit product policy based on an existing credit product policy.
    """
    return result


@client.get(
    "/policies/rewards",
    response_map={200: schemas.PolicyRewardPage, default: schemas.Error},
)
def list_reward_policies(
    result: schemas.Error | schemas.PolicyRewardPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.PolicyRewardPage:
    """List reward policies

        Retrieve an array of reward policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/policies/rewards",
    response_map={201: schemas.PolicyRewardResponse, default: schemas.Error},
)
def create_reward_policy(
    result: schemas.Error | schemas.PolicyRewardResponse, data: schemas.PolicyRewardReq
) -> schemas.Error | schemas.PolicyRewardResponse:
    """Create reward policy

    Create a new reward policy.
    """
    return result


@client.get(
    "/policies/rewards/{token}",
    response_map={200: schemas.PolicyRewardResponse, default: schemas.Error},
)
def retrieve_reward_policy(
    result: schemas.Error | schemas.PolicyRewardResponse, token: str
) -> schemas.Error | schemas.PolicyRewardResponse:
    """Retrieve reward policy

    Retrieve a reward policy.
    """
    return result


@client.put(
    "/policies/rewards/{token}",
    response_map={200: schemas.PolicyRewardResponse, default: schemas.Error},
)
def update_reward_policy(
    result: schemas.Error | schemas.PolicyRewardResponse,
    data: schemas.PolicyRewardReq,
    token: str,
) -> schemas.Error | schemas.PolicyRewardResponse:
    """Update reward policy

    Update a reward policy.
    """
    return result


@client.post(
    "/policies/rewards/{token}/clone",
    response_map={201: schemas.PolicyRewardResponse, default: schemas.Error},
)
def clone_reward_policy(
    result: schemas.Error | schemas.PolicyRewardResponse, data: None, token: str
) -> schemas.Error | schemas.PolicyRewardResponse:
    """Clone reward policy

    Create a new reward policy based on existing reward policy.
    """
    return result


@client.get(
    "/products", response_map={200: schemas.ProductsPage, default: schemas.Error}
)
def list_products(
    result: schemas.Error | schemas.ProductsPage,
    status: typing.Optional[list[schemas.ResourceStatus]] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.ProductsPage:
    """List credit products

        Retrieve an array of credit products.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/products", response_map={201: schemas.ProductResponse, default: schemas.Error}
)
def create_product(
    result: schemas.Error | schemas.ProductResponse, data: schemas.ProductCreateReq
) -> schemas.Error | schemas.ProductResponse:
    """Create credit product

    Create a credit product.
    """
    return result


@client.get(
    "/products/{token}",
    response_map={200: schemas.ProductResponse, default: schemas.Error},
)
def retrieve_product(
    result: schemas.Error | schemas.ProductResponse, token: str
) -> schemas.Error | schemas.ProductResponse:
    """Retrieve credit product

    Retrieve a credit product.
    """
    return result


@client.get(
    "/products/{token}/lineage",
    response_map={200: schemas.ProductsPage, default: schemas.Error},
)
def lineage_products(
    result: schemas.Error | schemas.ProductsPage,
    token: str,
    status: typing.Optional[list[schemas.ResourceStatus]] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.ProductsPage:
    """Retrieve credit product lineage

        Retrieve the lineage of a credit product, which is an array of related credit products whose lineage can be traced back to the same original credit product.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.get(
    "/programgateways",
    response_map={200: schemas.ProgramGatewayPage, default: schemas.Error},
)
def list_program_gateways(
    result: schemas.Error | schemas.ProgramGatewayPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.ProgramGatewayPage:
    """List Program Gateways

        Retrieve an array of existing Credit Program Gateways.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.post(
    "/programgateways",
    response_map={201: schemas.ProgramGatewayResponse, default: schemas.Error},
)
def create_program_gateway(
    result: schemas.Error | schemas.ProgramGatewayResponse,
    data: schemas.ProgramGatewayCreateReq,
) -> schemas.Error | schemas.ProgramGatewayResponse:
    """Create Program Gateway

        Create a new Credit Program Gateway.

    Use this endpoint to configure your Program Gateway to receive gateway requests from Marqeta's credit platform.
    You can create multiple Program Gateways, but only one can be active per credit program.

    [NOTE]
    To create a Program Gateway, you must have consumer or admin credentials.
    """
    return result


@client.get(
    "/programgateways/{token}",
    response_map={200: schemas.ProgramGatewayResponse, default: schemas.Error},
)
def retrieve_program_gateway(
    result: schemas.Error | schemas.ProgramGatewayResponse, token: str
) -> schemas.Error | schemas.ProgramGatewayResponse:
    """Retrieve Program Gateway

    Retrieve an existing Credit Program Gateway.
    """
    return result


@client.put(
    "/programgateways/{token}",
    response_map={200: schemas.ProgramGatewayResponse, default: schemas.Error},
)
def update_program_gateway(
    result: schemas.Error | schemas.ProgramGatewayResponse,
    data: schemas.ProgramGatewayUpdateReq,
    token: str,
) -> schemas.Error | schemas.ProgramGatewayResponse:
    """Update Program Gateway

        Update an existing Credit Program Gateway.

    You may want to update a Program Gateway if you are switching it to active or inactive, updating the URL, username, or password, and more.
    """
    return result


@client.get("/programreserve/balances")
def get_programreserve_balances(
    result: schemas.ProgramReserveAccountBalance,
) -> schemas.ProgramReserveAccountBalance:
    """Retrieve reserve account balances

    Use this endpoint to return balances for your program reserve account (sometimes referred to as a _program funding account_).
    """
    return result


@client.get("/programreserve/deposits")
def get_program_reserve_deposits(
    result: None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> None:
    """

    .. deprecated::
        This operation is deprecated and may be removed in a future version.
    """
    return result


@client.post("/programreserve/deposits")
def deposit(result: None, data: schemas.ProgramReserveDepositRequest) -> None:
    """

    .. deprecated::
        This operation is deprecated and may be removed in a future version.
    """
    return result


@client.get("/programreserve/transactions")
def get_programreserve_transactions(
    result: schemas.ProgramReserveTransactionListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.ProgramReserveTransactionListResponse:
    """List program reserve transactions

        Use this endpoint to return a list of credits and debits made to your program reserve account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.
    """
    return result


@client.get(
    "/programs/funding",
    response_map={200: schemas.ProgramFundingPage, default: schemas.Error},
)
def get_program_fundings_by_short_code(
    result: schemas.Error | schemas.ProgramFundingPage,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
) -> schemas.Error | schemas.ProgramFundingPage:
    """List program fundings

    Retrieve an array of program funding entries.
    """
    return result


@client.get("/programtransfers")
def get_programtransfers(
    result: schemas.ProgramTransferListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    type_token: typing.Optional[str] = None,
) -> schemas.ProgramTransferListResponse:
    """List program transfers

        Use this endpoint to list all program transfers.

    To narrow your result set to program transfers of a particular type or that are associated with a particular account holder, include the appropriate parameters from the following URL Query Parameters table.
    This endpoint also supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-pagination, pagination>>, and <</core-api/sorting-and-pagination, sorting>>.
    """
    return result


@client.post("/programtransfers")
def post_programtransfers(
    result: schemas.ProgramTransferResponse, data: schemas.ProgramTransfer
) -> schemas.ProgramTransferResponse:
    """Create program transfer

        Use this endpoint to create a program transfer.
    Add the program transfer details to the body of the request in link:http://www.json.org/[JSON, window="_blank"] format.

    Include either `user_token` or `business_token` in the message body to specify the account holder whose general purpose account (GPA) will be debited by the program transfer.
    The user or business must already exist.

    [NOTE]
    If the GPA has insufficient funds to cover both the amount of the program transfer and all attached fees, then no funds are transferred.
    """
    return result


@client.get("/programtransfers/types")
def get_programtransfers_types(
    result: schemas.ProgramTransferTypeListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.ProgramTransferTypeListResponse:
    """List program transfer types

        Use this endpoint to list all program transfer types.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-pagination, pagination>>, and <</core-api/sorting-and-pagination, sorting>>.
    """
    return result


@client.post("/programtransfers/types")
def post_programtransfers_types(
    result: schemas.ProgramTransferTypeResponse,
    data: schemas.ProgramTransferTypeRequest,
) -> schemas.ProgramTransferTypeResponse:
    """Create program transfer type

        Use this endpoint to create a program transfer type.
    Add the program transfer details to the body of the request in link:http://www.json.org/[JSON, window="_blank"] format.

    You are required to pass in a `program_funding_source_token` to associate a program funding source with the program transfer type.
    You must therefore create a program funding source before creating a program transfer type.
    """
    return result


@client.get("/programtransfers/types/{type_token}")
def get_programtransfers_types_typetoken(
    result: schemas.ProgramTransferTypeResponse, type_token: str
) -> schemas.ProgramTransferTypeResponse:
    """Retrieve program transfer type

        Use this endpoint to retrieve a specific program transfer.
    Include the `type_token` path parameter to indicate the program transfer type to return.
    """
    return result


@client.put("/programtransfers/types/{type_token}")
def put_programtransfers_types_typetoken(
    result: schemas.ProgramTransferTypeResponse,
    data: schemas.ProgramTransferTypeRequest,
    type_token: str,
) -> schemas.ProgramTransferTypeResponse:
    """Update program transfer type

        Use this endpoint to update a program transfer type.
    Include the `type_token` path parameter to indicate the program transfer type to update.
    Add the modified detail parameters to the body of the request in link:http://www.json.org/[JSON, window="_blank"] format.
    Only values of parameters in the request are modified; all others are left unchanged.
    """
    return result


@client.get("/programtransfers/{token}")
def get_programtransfers_token(
    result: schemas.ProgramTransferResponse, token: str
) -> schemas.ProgramTransferResponse:
    """Retrieve program transfer

        Use this endpoint to retrieve a specific program transfer.
    Include the program transfer `token` path parameter to specify the program transfer to retrieve.
    """
    return result


@client.get("/pushtocards/disburse")
def get_pushtocards_disburse(
    result: schemas.PushToCardDisburseListResponse,
    count: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.PushToCardDisburseListResponse:
    """Lists all push-to-card disbursements"""
    return result


@client.post("/pushtocards/disburse")
def post_pushtocards_disburse(
    result: schemas.PushToCardDisbursementResponse,
    data: schemas.PushToCardDisburseRequest,
) -> schemas.PushToCardDisbursementResponse:
    """Initiates a push-to-card money disbursement"""
    return result


@client.get("/pushtocards/disburse/{token}")
def get_pushtocards_disburse_token(
    result: schemas.PushToCardDisbursementResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.PushToCardDisbursementResponse:
    """Returns a specific push-to-card disbursement"""
    return result


@client.get("/pushtocards/paymentcard")
def get_pushtocards_paymentcard(
    result: schemas.PushToCardListResponse,
    user_token: str,
    count: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.PushToCardListResponse:
    """Returns all push-to-card payment card details"""
    return result


@client.post("/pushtocards/paymentcard")
def post_pushtocards_paymentcard(
    result: schemas.PushToCardResponse, data: schemas.PushToCardRequest
) -> schemas.PushToCardResponse:
    """Adds an external card to which funds will be pushed"""
    return result


@client.get("/pushtocards/paymentcard/{token}")
def get_pushtocards_paymentcard_token(
    result: schemas.PushToCardResponse, token: str, fields: typing.Optional[str] = None
) -> schemas.PushToCardResponse:
    """Returns a specific paymentcard object"""
    return result


@client.get("/realtimefeegroups")
def get_realtimefeegroups(
    result: schemas.RealTimeFeeGroupListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.RealTimeFeeGroupListResponse:
    """List real-time fee groups

        Use this endpoint to list existing real-time fee groups.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.post("/realtimefeegroups")
def post_realtimefeegroups(
    result: schemas.RealTimeFeeGroup, data: schemas.RealTimeFeeGroupCreateRequest
) -> schemas.RealTimeFeeGroup:
    """Create real-time fee group

    Use this endpoint to create a real-time fee group.
    """
    return result


@client.get("/realtimefeegroups/{token}")
def get_realtimefeegroups_token(
    result: schemas.RealTimeFeeGroup, token: str
) -> schemas.RealTimeFeeGroup:
    """Retrieve real-time fee group

        Use this endpoint to retrieve a specific real-time fee group.
    Include the real-time fee group `token` path parameter to specify the real-time fee group to return.
    """
    return result


@client.put("/realtimefeegroups/{token}")
def put_realtimefeegroups_token(
    result: schemas.RealTimeFeeGroup, data: schemas.RealTimeFeeGroupRequest, token: str
) -> schemas.RealTimeFeeGroup:
    """Update real-time fee group

        Use this endpoint to update a real-time fee group.
    Include the real-time fee group `token` path parameter to specify the real-time fee group to update.
    """
    return result


@client.post("/simulate/authorization")
def post_simulate_authorization(
    result: schemas.SimulationResponseModel, data: schemas.AuthRequestModel
) -> schemas.SimulationResponseModel:
    """Simulates an authorization"""
    return result


@client.post("/simulate/authorization/advice")
def post_simulate_authorization_advice(
    result: schemas.SimulationResponseModel, data: schemas.AuthorizationAdviceModel
) -> schemas.SimulationResponseModel:
    """Simulates an authorization advice transaction"""
    return result


@client.post("/simulate/clearing")
def post_simulate_clearing(
    result: schemas.SimulationResponseModel, data: schemas.ClearingModel
) -> schemas.SimulationResponseModel:
    """Simulates a clearing/settlement transaction"""
    return result


@client.post("/simulate/directdeposits")
def post_simulate_directdeposits(
    result: schemas.DepositDepositResponse, data: schemas.DirectDepositRequest
) -> schemas.DepositDepositResponse:
    """Simulates the creation of direct deposit"""
    return result


@client.post("/simulate/financial")
def post_simulate_financial(
    result: schemas.SimulationResponseModel, data: schemas.FinancialRequestModel
) -> schemas.SimulationResponseModel:
    """Simulates a financial request (PIN debit) transaction with optional cash back"""
    return result


@client.post("/simulate/financial/advice")
def post_simulate_financial_advice(
    result: schemas.SimulationResponseModel, data: schemas.AuthorizationAdviceModel
) -> schemas.SimulationResponseModel:
    """Simulates a financial advice transaction"""
    return result


@client.post("/simulate/financial/balanceinquiry")
def post_simulate_financial_balanceinquiry(
    result: schemas.SimulationResponseModel, data: schemas.BalanceInquiryRequestModel
) -> schemas.SimulationResponseModel:
    """Simulates a balance inquiry"""
    return result


@client.post("/simulate/financial/originalcredit")
def post_simulate_financial_originalcredit(
    result: schemas.SimulationResponseModel, data: schemas.OrignalcreditRequestModel
) -> schemas.SimulationResponseModel:
    """Simulates an orignal credit transaction"""
    return result


@client.post("/simulate/financial/withdrawal")
def post_simulate_financial_withdrawal(
    result: schemas.SimulationResponseModel, data: schemas.WithdrawalRequestModel
) -> schemas.SimulationResponseModel:
    """Simulates an ATM withdrawal transaction"""
    return result


@client.post("/simulate/reversal")
def post_simulate_reversal(
    result: schemas.SimulationResponseModel, data: schemas.ReversalModel
) -> schemas.SimulationResponseModel:
    """Simulates a reversal transaction"""
    return result


@client.post(
    "/simulation/accounts/{account_token}/refunds/{refund_token}/transitions",
    response_map={201: schemas.RefundResponse, default: schemas.Error},
)
def simulate_transition_refund(
    result: schemas.Error | schemas.RefundResponse,
    data: schemas.SimulateRefundTransitionRequest,
    account_token: str,
    refund_token: str,
) -> schemas.Error | schemas.RefundResponse:
    """Simulate Refund Transition

    api to simulate status transition of a refund.
    """
    return result


@client.get("/spaces")
def get_spaces(result: None) -> None:
    """Get spaces."""
    return result


@client.post("/spaces")
def create_space(result: None, data: None) -> None:
    """Create space."""
    return result


@client.delete("/spaces/redis-queue/{queue_name}")
def delete_queue(result: None, queue_name: str) -> None:

    return result


@client.get("/spaces/{space}/{key}")
def get_space(
    result: None, space: str, key: str, timeout: typing.Optional[int] = None
) -> None:
    """Get space."""
    return result


@client.post("/spaces/{space}/{key}")
def create_space_for_key(
    result: None, data: None, space: str, key: str, timeout: typing.Optional[int] = None
) -> None:
    """Create space for key."""
    return result


@client.delete("/spaces/{space}/{key}")
def delete_space(result: None, space: str, key: str) -> None:
    """Delete space."""
    return result


@client.get(
    "/substatuses", response_map={200: schemas.SubstatusPage, default: schemas.Error}
)
def list_sub_statuses(
    result: schemas.Error | schemas.SubstatusPage,
    account_token: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
    is_active: typing.Optional[bool] = None,
    substatuses: typing.Optional[list[str]] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.Error | schemas.SubstatusPage:
    """List substatuses

        Retrieve an array of substatuses.
    This endpoint supports <</core-api/sorting-and-pagination,sorting and pagination>>.
    """
    return result


@client.post(
    "/substatuses",
    response_map={201: schemas.SubstatusResponse, default: schemas.Error},
)
def create_sub_status(
    result: schemas.Error | schemas.SubstatusResponse, data: schemas.SubstatusCreateReq
) -> schemas.Error | schemas.SubstatusResponse:
    """Create substatus

    Create a new substatus for a credit account, user, or business.
    """
    return result


@client.get(
    "/substatuses/{substatus_token}",
    response_map={200: schemas.SubstatusResponse, default: schemas.Error},
)
def retrieve_sub_status(
    result: schemas.Error | schemas.SubstatusResponse, substatus_token: str
) -> schemas.Error | schemas.SubstatusResponse:
    """Retrieve substatus

    Retrieve a user or account substatus.
    """
    return result


@client.put(
    "/substatuses/{substatus_token}",
    response_map={200: schemas.SubstatusResponse, default: schemas.Error},
)
def update_sub_status(
    result: schemas.Error | schemas.SubstatusResponse,
    data: schemas.SubstatusUpdateReq,
    substatus_token: str,
) -> schemas.Error | schemas.SubstatusResponse:
    """Update substatus

    Updating a substatus registers a new event that changes the substatus' state.
    """
    return result


@client.get("/transactions")
def get_transactions(
    result: schemas.TransactionModelListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    type_: typing.Optional[str] = None,
    user_token: typing.Optional[str] = None,
    business_token: typing.Optional[str] = None,
    acting_user_token: typing.Optional[str] = None,
    card_token: typing.Optional[str] = None,
    account_token: typing.Optional[str] = None,
    state: typing.Optional[str] = None,
    version: typing.Optional[str] = None,
    start_identifier: typing.Optional[int] = None,
) -> schemas.TransactionModelListResponse:
    """List transactions

        List all transactions.

    By default, this endpoint returns transactions conducted within the last 30 days.
    To return transactions older than 30 days, you must include the `start_date` and `end_date` query parameters in your request.

    By default, `GET /transactions` returns transactions having either `PENDING` or `COMPLETION` states.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.get("/transactions/fundingsource/{funding_source_token}")
def get_transactions_fundingsource_fundingsourcetoken(
    result: schemas.TransactionModelListResponse,
    funding_source_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    type_: typing.Optional[str] = None,
    polarity: typing.Optional[str] = None,
    version: typing.Optional[str] = None,
) -> schemas.TransactionModelListResponse:
    """List transactions for a funding account

        List transactions for a specific funding source.

    By default, this endpoint returns transactions conducted within the last 30 days.
    To return transactions older than 30 days, you must include the `start_date` and `end_date` query parameters in your request.

    By default, `GET /transactions/fundingsource/{funding_source_token}` returns transactions having either `PENDING` or `COMPLETION` states.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.get("/transactions/{token}")
def get_transactions_token(
    result: schemas.TransactionModel,
    token: str,
    fields: typing.Optional[str] = None,
    version: typing.Optional[str] = None,
) -> schemas.TransactionModel:
    """Retrieve transaction

        Retrieve a specific transaction.
    Include the `token` path parameter to identify the transaction.

    [NOTE]
    Transactions are not available in real time via this endpoint, and typically appear after 30 seconds.
    On occasion, a transaction may require up to four hours to appear.
    """
    return result


@client.get("/transactions/{token}/related")
def get_transactions_token_related(
    result: schemas.TransactionModelListResponse,
    token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
    start_date: typing.Optional[str] = None,
    end_date: typing.Optional[str] = None,
    type_: typing.Optional[str] = None,
    state: typing.Optional[str] = None,
    version: typing.Optional[str] = None,
) -> schemas.TransactionModelListResponse:
    """List related transactions

        List all transactions related to the specified transaction.

    By default, this endpoint returns transactions conducted within the last 30 days.
    To return transactions older than 30 days, you must include the `start_date` and `end_date` query parameters in your request.

    By default, this endpoint returns transactions of any state.
    To return transactions in specific states, you must include the `state` query parameter in your request.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.get("/users")
def get_users(
    result: schemas.UserCardHolderListResponse,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    search_type: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.UserCardHolderListResponse:
    """List users

        To return an array of all of a program's users, send a `GET` request to the `/users` endpoint.
    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    To narrow your result set to users that match certain criteria, see the <<search_users,Search users>> endpoint.

    The `business_token` field is conditionally returned in the response (it cannot be set through the API).
    You can use this field in conjunction with the `parent_token` field to determine whether the user has a parent or grandparent that is a business:

    [cols="1,1,1"]
    |===
    | parent_token | business_token | Description

    | Not populated
    | Not populated
    | User does not have a parent.

    | Populated
    | Not populated
    | User's parent is a user.

    | Populated; matches `business_token`
    | Populated; matches `parent_token`
    | User's parent is a business.

    | Populated; does not match `business_token`
    | Populated; does not match `parent_token`
    | User's parent is a user and their grandparent is a business.
    |===
    """
    return result


@client.post("/users")
def post_users(
    result: schemas.UserCardHolderResponse, data: schemas.CardHolderModel
) -> schemas.UserCardHolderResponse:
    """Create user

        This endpoint enables you to create a user.
    A new user's initial status depends on the <</core-api/kyc-verification, Know Your Customer (KYC) requirements>> of the program or associated <</core-api/account-holder-groups, account holder group>>.

    [cols="1,1,1,1"]
    |===
    | KYC Required | Initial User Status | User Active on Creation | User Limitations

    | Always
    | `UNVERIFIED`
    | Optional
    | Cannot load funds; cannot activate cards.

    | Conditionally
    | `LIMITED`
    | Optional
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    | Never
    | `ACTIVE`
    | Required
    | None.
    |===

    [NOTE]
    Use the `/usertransitions` endpoints to transition user resources between statuses and to view the history of a user's status.
    Do not set the value of the `user.active` field directly.
    For more information on status changes, see <</core-api/user-transitions#postUsertransitions, Create User Transition>>.

    To perform KYC verification on users, the user object must have the following fields configured:

    * `first_name` (legal first name only, no prefixes)
    * `last_name` (legal last name only, no suffixes)
    * `address1` (cannot be a PO Box)
    * `city`
    * `state`
    * `postal_code`
    * `country`
    * `birth_date`
    * `identifications`
    * `phone` (required in some cases)
    * `email` (required in some cases)

    [NOTE]
    The `identifications` requirement depends on your program's configuration.
    To determine if you should provide a full or abbreviated identification number, contact your Marqeta representative.
    KYC verification requires the full Social Security Number (SSN) or Individual Taxpayer Identification Number (ITIN) of the user.

    To create a child user, you must identify the parent user or business and determine whether the child user shares an account with the parent.

    The parent must be an existing user or business.
    On the child user, set the `parent_token` field to the value of the parent's `token` field.
    If either the parent or the grandparent is a business, a `business_token` field is added to the user.
    This field's value is set to the token of either the parent or grandparent (whichever is the business).

    The `uses_parent_account` field determines whether the child shares balances with the parent (`true`) or whether the child balances are independent of the parent (`false`).
    If you do not specify a value for `uses_parent_account`, it is set to `false` by default (the user does not share the parent's balance) and returned in the response body.
    This field cannot be updated, so you must decide upon creation whether the child user shares the parent balance.

    Sharing an account with a parent user affects how the child user interacts with cards as follows:

    * A child user cannot spend funds if its parent is not active.
    * An active child user can activate cards, whether the parent is active or not.
    """
    return result


@client.post("/users/auth/changepassword")
def post_users_auth_changepassword(
    result: None, data: schemas.PasswordUpdateModel
) -> None:
    """Update user password

        To change a user password, send a `POST` request to the `/users/auth/changepassword` endpoint and include the `current_password` and `new_password` in link:http://www.json.org/[JSON, window="_blank"] format in the body of the request.
    This endpoint operates in the context of a currently logged-in user.

    A successful password change returns an empty response body with a response code of `204 No Content`.
    """
    return result


@client.post("/users/auth/clientaccesstoken")
def post_users_auth_clientaccesstoken(
    result: schemas.ClientAccessTokenResponse, data: schemas.ClientAccessTokenRequest
) -> schemas.ClientAccessTokenResponse:
    """Create client access token

        Each time you want to display a virtual card's sensitive data (for example, when using `marqeta.js`), you must first request a new, single-use client access token from the Marqeta platform by sending a `POST` request to the `/users/auth/clientaccesstoken` endpoint.
    Unredeemed client access tokens expire after five minutes.
    """
    return result


@client.get("/users/auth/clientaccesstoken/{token}")
def get_users_auth_clientaccesstoken_token(
    result: schemas.ClientAccessTokenResponse,
    token: str,
    application_token: typing.Optional[str] = None,
) -> schemas.ClientAccessTokenResponse:
    """Retrieve client access token

    To retrieve application and card information using a client access token, send a `GET` request to the `/users/auth/clientaccesstoken/{token}` endpoint.
    """
    return result


@client.post("/users/auth/login")
def post_users_auth_login(
    result: schemas.LoginResponseModel, data: schemas.LoginRequestModel
) -> schemas.LoginResponseModel:
    """Log in user

        To log in a user and return a user access token, send a `POST` request to the `/users/auth/login` endpoint and include the user details in link:http://www.json.org/[JSON, window="_blank"] format in the body of the request.

    [TIP]
    To check a user's credentials without logging out the user, call the `/users/auth/onetime` endpoint.
    """
    return result


@client.post("/users/auth/logout")
def post_users_auth_logout(result: None, data: None) -> None:
    """Log out user

        To log out a user, send a `POST` request to the `/users/auth/logout` endpoint.

    A successful logout returns an empty response body with a response code of `204 No Content`.
    """
    return result


@client.post("/users/auth/onetime")
def post_users_auth_onetime(
    result: schemas.AccessTokenResponse, data: schemas.OneTimeRequestModel
) -> schemas.AccessTokenResponse:
    """Create single-use token

        This endpoint returns a single-use access token.
    This type of token authorizes a single request to access API endpoints and data associated with a particular user.
    A single-use access token differs from a user access token (as returned by `POST` `/users/auth/login`) only in the number of times it can be used.

    To return a single-use access token, send a `POST` request to the `/users/auth/onetime` endpoint.
    Provide one of these sets of input data:

    * *Case #1* – Application token and user access token
    * *Case #2* – Application token, admin access token, and user token
    * *Case #3* – Application token, user's Marqeta password, and user's email address

    In each case, provide the application token as the HTTP Basic Authentication username in the request header's Authorization field.
    When applicable, provide the user access token or admin access token as the HTTP Basic Authentication password.
    When applicable, provide the user token or user's Marqeta password and email address in link:http://www.json.org/[JSON, window="_blank"] format in the request body.

    Before instantiating an embedded Marqeta widget, call this endpoint to obtain the single-use access token required as input (cases #1 and #2).

    This endpoint is also useful when you want to check a user's credentials before performing a sensitive operation without having to log out the user (case #3).

    [NOTE]
    Calling this endpoint and returning a single-use access token does not invalidate the user's current user access token.
    """
    return result


@client.post("/users/auth/resetpassword")
def post_users_auth_resetpassword(
    result: None, data: schemas.ResetUserPasswordEmailModel
) -> None:
    """Request user password reset token

        Use this endpoint to generate a password reset token for a user.
    Send a `POST` request to the `/users/auth/resetpassword` endpoint and include the user's email address in link:http://www.json.org/[JSON, window="_blank"] format in the body of the request.
    This request generates and sends an email message containing the `user_token` and `password_reset_token` to the user's email address.
    You must customize the email message with a link that passes the `user_token` and `password_reset_token` to a web page where a subsequent request updates the password.

    A successful request returns an empty response body with a response code of `204 No Content`.
    """
    return result


@client.post("/users/auth/resetpassword/{token}")
def post_users_auth_resetpassword_token(
    result: None, data: schemas.ResetUserPasswordModel, token: str
) -> None:
    """Reset user password

        To reset the user's password, send a `POST` request to the `/users/auth/resetpassword/{token}` endpoint that includes a password reset token generated using the `POST /users/auth/resetpassword` operation.
    Include the `user_token` and `new_password` in link:http://www.json.org/[JSON, window="_blank"] format in the body of the request.
    Include the `password_reset_token` as a path parameter.

    A successful password reset returns an empty response body with a response code of `204 No Content`.
    """
    return result


@client.post("/users/auth/verifyemail")
def post_users_auth_verifyemail(result: None, data: None) -> None:
    """Request email verification token

        Send a `POST` request to the `/users/auth/verifyemail` endpoint to request an email verification token.
    No input parameters are required because this operation is performed in the context of an authenticated user.

    This initial request generates and sends an email message containing the email verification token to the cardholder's email address.
    This email message must include a link that passes the email verification token to a web page where a subsequent request verifies the email address.

    A successful request returns an empty response body with a response code of `204 No Content`.
    """
    return result


@client.post("/users/auth/verifyemail/{token}")
def post_users_auth_verifyemail_token(result: None, data: None, token: str) -> None:
    """Verify email address

        To verify a user's email address, send a `POST` request to the `/users/auth/verifyemail/{email_verification_token}` endpoint that includes an `email_verification_token` generated using the `POST /users/auth/verifyemail` operation.
    Include the `email_verification_token` as a path parameter.

    A successful email verification returns an empty response body with a response code of `204 No Content`.
    """
    return result


@client.post("/users/lookup")
def post_users_lookup(
    result: schemas.UserCardHolderListResponse,
    data: schemas.UserCardHolderSearchModel,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    search_type: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.UserCardHolderListResponse:
    """Search users

        To search for one or more users, send a `POST` request to the `/users/lookup` endpoint.
    Include in the message body any parameters by which you want to query.
    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.get("/users/phonenumber/{phone_number}")
def get_users_phonenumber_phonenumber(
    result: schemas.UserCardHolderListResponse,
    phone_number: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.UserCardHolderListResponse:
    """Lists all users who match a phone number"""
    return result


@client.get("/users/{parent_token}/children")
def get_users_parenttoken_children(
    result: schemas.UserCardHolderListResponse,
    parent_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.UserCardHolderListResponse:
    """List user child accounts

        To retrieve users who are children of a parent user or business, send a `GET` request to the `/users/{parent_token}/children` endpoint.
    Include the parent's user or business token as a URL path parameter.

    The `business_token` field is conditionally returned in the response (it cannot be set through the API).
    You can use this field in conjunction with the `parent_token` field to determine whether the user has a parent or grandparent that is a business:

    [cols="1,1,1"]
    |===
    | parent_token | business_token | Description

    | Not populated
    | Not populated
    | User does not have a parent.

    | Populated
    | Not populated
    | User's parent is a user.

    | Populated; matches `business_token`
    | Populated; matches `parent_token`
    | User's parent is a business.

    | Populated; does not match `business_token`
    | Populated; does not match `parent_token`
    | User's parent is a user and their grandparent is a business.
    |===

    This endpoint supports <</core-api/field-filtering, field filtering>>.
    """
    return result


@client.get("/users/{token}")
def get_users_token(
    result: schemas.UserCardHolderResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.UserCardHolderResponse:
    """Retrieve user

        To retrieve a specific user, send a `GET` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to return.

    The `business_token` field is conditionally returned in the response (it cannot be set through the API).
    You can use this field in conjunction with the `parent_token` field to determine whether the user has a parent or grandparent that is a business:

    [cols="1,1,1"]
    |===
    | parent_token | business_token | Description

    | Not populated
    | Not populated
    | User does not have a parent.

    | Populated
    | Not populated
    | User's parent is a user.

    | Populated; matches `business_token`
    | Populated; matches `parent_token`
    | User's parent is a business.

    | Populated; does not match `business_token`
    | Populated; does not match `parent_token`
    | User's parent is a user and their grandparent is a business.
    |===

    This endpoint supports <</core-api/field-filtering, field filtering>>.
    """
    return result


@client.put("/users/{token}")
def put_users_token(
    result: schemas.CardHolderModel, data: schemas.UserCardHolderUpdateModel, token: str
) -> schemas.CardHolderModel:
    """Update user

        To update a specific user resource, send a `PUT` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to update.

    To unlink a child user account from a parent account, pass a null value to the `parent_token` field of the child user resource.
    """
    return result


@client.get("/users/{token}/notes")
def get_users_token_notes(
    result: schemas.CardHolderNoteListResponse,
    token: str,
    start_index: typing.Optional[int] = None,
    count: typing.Optional[int] = None,
    created_by: typing.Optional[str] = None,
    created_by_user_role: typing.Optional[str] = None,
    include_private: typing.Optional[bool] = None,
    search_type: typing.Optional[str] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.CardHolderNoteListResponse:
    """Lists cardholder notes"""
    return result


@client.post("/users/{token}/notes")
def post_users_token_notes(
    result: schemas.CardholderNoteResponseModel,
    data: schemas.CardholderNoteRequestModel,
    token: str,
) -> schemas.CardholderNoteResponseModel:
    """Creates a note for the cardholder"""
    return result


@client.put("/users/{token}/notes/{notes_token}")
def put_users_token_notes_notestoken(
    result: schemas.CardholderNoteResponseModel,
    data: schemas.CardholderNoteUpdateRequestModel,
    token: str,
    notes_token: str,
) -> schemas.CardholderNoteResponseModel:
    """Updates a specific note for a cardholder"""
    return result


@client.get("/users/{token}/ssn")
def get_users_token_ssn(
    result: schemas.SsnResponseModel, token: str, full_ssn: typing.Optional[bool] = None
) -> schemas.SsnResponseModel:
    """Retrieve user identification number

        To retrieve the government-issued identification number for a user, send a `GET` request to the `/users/{token}/ssn` endpoint.
    Include the `token` path parameter to specify the user whose identification number (SSN, ITIN, TIN, NIN, SIN) you wish to return.
    You can indicate whether to return the full number or the last four digits only.
    """
    return result


@client.post("/usertransitions")
def post_usertransitions(
    result: schemas.UserTransitionResponse, data: schemas.UserTransitionRequest
) -> schemas.UserTransitionResponse:
    """Create user transition

        This endpoint enables you to change a user's status, depending on your role and the previous status change.
    By changing a user's status, you can control the user's capabilities and the setting of the `user.active` field.
    Do not set the value of the `user.active` field directly.

    [cols="2a,4a,3a"]
    |===
    | The user.status Field | Description | User Limitations

    | `UNVERIFIED`
    | Initial status of a new user belonging to an account holder group where KYC is always required.

    *Allowable Transitions:*  +
    `ACTIVE`, `CLOSED`, `TERMINATED`
    | Cannot activate cards or load funds.

    *user.active Field:*  +
    `false`

    | `LIMITED`
    | Initial status of a new user belonging to an account holder group where KYC is conditionally required.

    *Allowable Transitions:*  +
    `ACTIVE`, `SUSPENDED`, `CLOSED`
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    *user.active Field:*  +
    `true`

    | `ACTIVE`
    | Status of a user who has passed KYC, or initial status of a new user belonging to an account holder group where KYC is never required.

    *Allowable Transitions:*  +
    `SUSPENDED`, `CLOSED`, `UNVERIFIED`
    | None.

    *user.active Field:*  +
    `true`

    | `SUSPENDED`
    | The user is temporarily inactive.

    Transitioning a suspended user to the `ACTIVE` status is restricted, based on your role and the details of the previous status change.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `CLOSED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `CLOSED`
    | The user is permanently inactive.

    In general, the `CLOSED` status should be terminal.
    For exceptional cases, you can transition a user to other statuses, depending on your role and the details of the previous status change.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `SUSPENDED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `TERMINATED`
    | The user account is permanently closed.
    Use the `TERMINATED` state to comply with regulatory requirements, such as the requirement that a user account be irreversibly closed when it does not pass Know Your Customer (KYC) verification.

    *NOTE:* `TERMINATED` is a terminal status.
    You must have the Admin or Program Manager role to transition a user to the `TERMINATED` state.
    You cannot transition a user from `TERMINATED` to any other state.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*   +
    None
    | Cannot load funds, activate cards, or transact.

    *The user.active field:*   +
    `false`

    |===

    [NOTE]
    The Marqeta platform transitions a user's status in response to certain events.
    For example, a user in the `UNVERIFIED` status is transitioned to `ACTIVE` when the user passes KYC verification.
    """
    return result


@client.get("/usertransitions/user/{user_token}")
def get_usertransitions_user_usertoken(
    result: schemas.UserTransitionListResponse,
    user_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.UserTransitionListResponse:
    """List transitions for user

    List all transitions for a given user.
    """
    return result


@client.get("/usertransitions/{token}")
def get_usertransitions_token(
    result: schemas.UserTransitionResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.UserTransitionResponse:
    """Retrieve user transition

    Retrieve a user transition.
    """
    return result


@client.get("/velocitycontrols")
def get_velocitycontrols(
    result: schemas.VelocityControlListResponse,
    card_product: typing.Optional[str] = None,
    user: typing.Optional[str] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.VelocityControlListResponse:
    """List velocity controls

        Retrieves a list of all the velocity controls associated with a specific user or card product, or lists all the velocity controls defined for your program.

    Include either a `user` or a `card_product` query parameter to indicate the user or card product whose associated velocity controls you want to retrieve (do not include both).

    To list all velocity controls for your program, omit the `user` and `card_product` query parameters from your request.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.post("/velocitycontrols")
def post_velocitycontrols(
    result: schemas.VelocityControlResponse, data: schemas.VelocityControlRequest
) -> schemas.VelocityControlResponse:
    """Create velocity control

        Limits how much and how frequently a user can spend funds.
    If multiple velocity controls apply to the same user, the user cannot exceed any of the defined spending limits.

    [TIP]
    You can create program-level controls in the sandbox environment.
    However, you must work with your Marqeta representative to create program-level controls in a production environment.
    """
    return result


@client.get("/velocitycontrols/account/{account_token}/available")
def get_velocitycontrols_account_account_token_available(
    result: schemas.VelocityControlBalanceListResponse, account_token: str
) -> schemas.VelocityControlBalanceListResponse:
    """Retrieve velocity control available balances for an account token"""
    return result


@client.get(
    "/velocitycontrols/cardgroup/{card_group_token}/available",
    response_map={200: schemas.VelocityControlBalancePage, default: schemas.Error},
)
def list_velocity_controls_card_group_balances(
    result: schemas.Error | schemas.VelocityControlBalancePage, card_group_token: str
) -> schemas.Error | schemas.VelocityControlBalancePage:
    """List Velocity Controls Card Group Balances

    Get a list of all Velocity Controls Card Group Balances in the program
    """
    return result


@client.get("/velocitycontrols/user/{user_token}/available")
def get_velocitycontrols_user_usertoken_available(
    result: schemas.VelocityControlBalanceListResponse,
    user_token: str,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.VelocityControlBalanceListResponse:
    """List user velocity control balances

        Retrieves a list of the available balances of the velocity controls associated with a user.
    This operation is unavailable for velocity controls with a window of `TRANSACTION`, because available balances do not apply to single-transaction velocity windows.

    Depending on the control, the balance can include an available monetary amount, the number of transactions remaining, and the number of days remaining in the time window.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-pagination, pagination>>.
    """
    return result


@client.get("/velocitycontrols/{token}")
def get_velocitycontrols_token(
    result: schemas.VelocityControlResponse,
    token: str,
    fields: typing.Optional[str] = None,
) -> schemas.VelocityControlResponse:
    """Returns a specific velocity control

    Retrieves a specific velocity control.
    """
    return result


@client.put("/velocitycontrols/{token}")
def put_velocitycontrols_token(
    result: schemas.VelocityControlResponse,
    data: schemas.VelocityControlUpdateRequest,
    token: str,
) -> schemas.VelocityControlResponse:
    """Update velocity control

    Updates a specific velocity control.
    """
    return result


@client.delete("/velocitycontrols/{token}")
def delete_velocitycontrols_token(
    result: schemas.VelocityControlResponse, token: str
) -> schemas.VelocityControlResponse:
    """Sets a specific velocity control to inactive to soft delete it"""
    return result


@client.get("/webhooks")
def get_webhooks(
    result: schemas.WebhookResponseModelListResponse,
    active: typing.Optional[bool] = None,
    count: typing.Optional[int] = None,
    start_index: typing.Optional[int] = None,
    fields: typing.Optional[str] = None,
    sort_by: typing.Optional[str] = None,
) -> schemas.WebhookResponseModelListResponse:
    """List webhooks

        Returns an array of all webhooks.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-pagination, sorting>>, and <</core-api/sorting-and-pagination, pagination>>.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely, and then <</core-api/webhooks#put, update the webhook subscription>>.
    """
    return result


@client.post("/webhooks")
def post_webhooks(
    result: schemas.WebhookResponseModel, data: schemas.WebhookRequestModel
) -> schemas.WebhookResponseModel:
    """Create webhook

        Creates a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.
    """
    return result


@client.put("/webhooks/customheaders/{token}")
def put_webhooks_custom_headers_token(
    result: schemas.WebhookResponseModel,
    data: schemas.WebhookUpdateCustomHeaderRequest,
    token: str,
) -> schemas.WebhookResponseModel:
    """Update webhook custom headers

    Adds or updates a webhook's custom HTTP headers.
    """
    return result


@client.post(
    "/webhooks/{event_type}/{resource_token}",
    response_map={
        200: schemas.WebhookEventResendContainerResponse,
        default: schemas.Error,
    },
)
def resend_webhook_event(
    result: schemas.Error | schemas.WebhookEventResendContainerResponse,
    data: None,
    event_type: str,
    resource_token: str,
) -> schemas.Error | schemas.WebhookEventResendContainerResponse:
    """Resend credit event notification

        Resends a credit event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is empty.
    The event notification is resent to your webhook endpoint and also returned in the response to this request.

    For details on how to configure your webhook endpoint, see the About Webhooks <</developer-guides/about-webhooks#_tutorial, tutorial>>.
    For the complete `/webhooks` endpoint reference, see <</core-api/webhooks, Webhooks>>.
    """
    return result


@client.get("/webhooks/{token}")
def get_webhooks_token(
    result: schemas.WebhookResponseModel, token: str
) -> schemas.WebhookResponseModel:
    """Retrieve webhook

        Retrieves a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely, and then <</core-api/webhooks#put, update the webhook subscription>>.
    """
    return result


@client.put("/webhooks/{token}")
def put_webhooks_token(
    result: schemas.WebhookResponseModel, data: schemas.WebhookBaseModel, token: str
) -> schemas.WebhookResponseModel:
    """Update webhook

        Updates a webhook.

    You can also use this endpoint to disable webhooks you no longer want to receive—there is no `DELETE` method available to remove unneeded webhooks.
    To disable a webhook, use this endpoint to set its `active` field to `false`.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.
    When modifying authentication credentials, update the endpoint configuration before updating your webhook subscription to avoid missing any important event notifications.

    For instructions on managing your webhooks via the Developer Dashboard, see the <</developer-guides/developer-tools/#_to_disable_a_webhook, Developer Tools>> guide.
    """
    return result


@client.post("/webhooks/{token}/ping")
def post_webhooks_token_ping(
    result: schemas.WebhookPingModel, data: None, token: str
) -> schemas.WebhookPingModel:
    """Ping webhook

        Pings your webhook endpoint.

    Send a ping request to your webhook endpoint to validate credentials and connectivity.
    Your webhook endpoint must be configured to respond.

    === Configuring your webhook endpoint

    When the Marqeta platform receives the ping request, it sends a `POST` request containing the following body to the URL of your webhook endpoint:

    [#ping-webhook-sample]
    [source,json]
    ----
    {
      "pings": [
        {
          "token": "marqeta",
          "payload": "healthcheck"
        }
      ]
    }
    ----

    To indicate that it is functioning properly, your webhook endpoint must respond with a status code of `200` (see <</developer-guides/signature-verification, Signature Verification>> for a code example that identifies a ping request).
    The response can optionally include a link:http://www.json.org/[JSON, window="_blank"]-formatted body, for example:

    [#ping-webhook-sample-2]
    [source,json]
    ----
    {"my_endpoint_status": "alive"}
    ----

    The Marqeta platform then responds to its requestor by echoing, as-is, the response code and body received from your webhook endpoint.

    === Using the ping facility

    To ping a webhook endpoint, send a `POST` request to `/webhooks/{token}/ping` and use the `token` path parameter to specify which webhook you want to reach.
    Include an empty, link:http://www.json.org/[JSON, window="_blank"]-formatted body in the request, that is:

    [#ping-webhook-sample-3]
    [source,json]
    ----
    {}
    ----

    The following chain of actions occurs during the successful execution of a ping operation:

    . The Marqeta platform receives the ping request (`POST` to `/webhooks/{token}/ping`).
    . The Marqeta platform sends a request to your webhook endpoint.
    . Your webhook endpoint responds with a status code of "200" and an optional body.
    . The Marqeta platform responds to its requestor by echoing, as-is, the response code and body it received from your webhook endpoint.

    [NOTE]
    If the customer-hosted endpoint fails to respond within five seconds, the Marqeta platform times out the request and responds with the following message body (where `<optional message>` represents additional details you can choose to include in the response):

    [#ping-webhook-sample-4]
    [source,json]
    ----
    {
      "error_message": "Webhook operation failed " + <optional message>,
      "error_code": "422600"
    }
    ----

    Failed pings are not automatically retried.
    """
    return result


@client.post("/webhooks/{token}/{event_type}/{event_token}")
def post_webhooks_token_eventtype_eventtoken(
    result: None, data: None, token: str, event_type: str, event_token: str
) -> None:
    """Resend event notification

        Resends an event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is empty.
    The event notification is resent to your webhook endpoint and is also returned in the response to this request.
    """
    return result
