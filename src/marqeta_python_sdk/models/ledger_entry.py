from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.ledger_entry_group import LedgerEntryGroup
from ..models.ledger_entry_status import LedgerEntryStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ledger_entry_detail_object import LedgerEntryDetailObject
    from ..models.ledger_entry_metadata_type_0 import LedgerEntryMetadataType0
    from ..models.original_currency import OriginalCurrency


T = TypeVar("T", bound="LedgerEntry")


@_attrs_define
class LedgerEntry:
    """Contains information about a ledger entry.

    Attributes:
        account_token (str): Unique identifier of the credit account associated with the credit card used to make the
            ledger entry.
        amount (float): Amount of the ledger entry.
        card_token (str): Unique identifier of the credit card used to make the ledger entry.
        created_time (datetime.datetime): Date and time when the ledger entry was created on Marqeta's credit platform,
            in UTC.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        detail_token (str): Unique identifier of the ledger entry's full details.
        group (LedgerEntryGroup): Group to which the ledger entry belongs.
        id (str): Eight-digit numeric identifier of the ledger entry, an alternate identifier to the UUID that is useful
            for remembering and referencing.
        impact_time (datetime.datetime): Date and time when the ledger entry impacts the account balance.

            For purchases, this is the time of the authorization.

            For purchase authorization clearings, this is the time when the transaction is settled.
        memo (str): Merchant name or description for the ledger entry. Example: Whole Foods Market.
        request_time (datetime.datetime): For purchases, the date and time of the authorization, which is when the user
            initiates the ledger entry.

            For other ledger entry groups, equivalent to `impact_time`.
        status (LedgerEntryStatus): Status of the ledger entry when it was initially recorded and had an impact on the
            balance, either `PENDING` or `POSTED`.
            This field is immutable and may not represent the current status.

            To view the current status of purchases, refunds, OCTs, and payments, see the `detail_object.state` field.
            These journal entries start in `PENDING` and can transition to `CLEARED`, `DECLINED`, or `ERROR`.
            This transition of status is only sent through webhook event notifications.

            Ledger entries that are final transactions, such as clearings, start and remain in a `POSTED` state.

            *NOTE*:
            `CLEARED` status does not have an impact on the account balance and is only sent through webhook event
            notifications.
            For `CLEARED` status, `impact_time`, `request_time`, `created_time`, `token`, and `id` are returned blank.

            `DECLINED` and `ERROR` statuses do not impact the account balance but ARE recorded in the ledger with full
            details including metadata about the failure reason.
        token (str): Unique identifier of the ledger entry.
        type_ (str): Ledger entry event type. Example: `authorization.clearing`.
        detail_object (LedgerEntryDetailObject | Unset): Contains the ledger entry's full details.
            The fields returned in this object vary based on the ledger entry group.

            The following lists each ledger entry group and the specific fields returned for each group.

            * Purchases and refunds: see the <</core-api/transactions#getTransactions, transactions>> response fields.

            * Disputes: see the <</core-api/credit-account-disputes#retrieveDispute, account disputes response fields.>>

            * Original credit transaction (OCT): see the <</core-api/push-to-card-
            payments#_create_push_to_card_disbursement, Push-to-Card disbursement>> fields.

            * Rewards: see the <</core-api/credit-account-rewards#createReward, account reward>> response fields.

            * Payments: see the <</core-api/credit-account-payments#retrievePayment, account payment>> response fields.

            * Balance refunds: see the <</core-api/credit-account-balance-refunds#createBalanceRefund, balance refund>>
            response fields.

            * Adjustments: see the <</core-api/credit-account-adjustments#retrieveAdjustment, account adjustment>> response
            fields.

            * Interest and fees: see fields below.
        metadata (LedgerEntryMetadataType0 | None | Unset): Contains key-value pairs with additional information about
            the ledger entry.

            For `DECLINED` and `ERROR` status ledger entries, this field contains diagnostic information extracted from the
            transaction gateway response:

            * `funding.gatewayLog.message` - Gateway decline or error message
            * `funding.gatewayLog.timedOut` - Whether the gateway request timed out ("true" or "false")
            * `funding.gateway.response.code` - Gateway HTTP response code
            * `funding.gateway.response.data.jitFunding.memo` - Additional context from JIT funding
            * `funding.gateway.response.data.jitFunding.declineReason` - Specific decline reason (e.g.,
            "INSUFFICIENT_FUNDS", "CARD_EXPIRED")

            This field is `null` for successful transactions with `PENDING` or `POSTED` status.
        original_currency (OriginalCurrency | Unset): Original Currency
        related_token (str | Unset): Unique identifier of the original ledger entry.
            If the current ledger entry is the original, this field is returned empty.
        root_token (str | Unset): Unique identifier of the root ledger entry.
            If the current ledger entry is the root, this field is returned empty.
    """

    account_token: str
    amount: float
    card_token: str
    created_time: datetime.datetime
    currency_code: CurrencyCode
    detail_token: str
    group: LedgerEntryGroup
    id: str
    impact_time: datetime.datetime
    memo: str
    request_time: datetime.datetime
    status: LedgerEntryStatus
    token: str
    type_: str
    detail_object: LedgerEntryDetailObject | Unset = UNSET
    metadata: LedgerEntryMetadataType0 | None | Unset = UNSET
    original_currency: OriginalCurrency | Unset = UNSET
    related_token: str | Unset = UNSET
    root_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ledger_entry_metadata_type_0 import LedgerEntryMetadataType0

        account_token = self.account_token

        amount = self.amount

        card_token = self.card_token

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code.value

        detail_token = self.detail_token

        group = self.group.value

        id = self.id

        impact_time = self.impact_time.isoformat()

        memo = self.memo

        request_time = self.request_time.isoformat()

        status = self.status.value

        token = self.token

        type_ = self.type_

        detail_object: dict[str, Any] | Unset = UNSET
        if not isinstance(self.detail_object, Unset):
            detail_object = self.detail_object.to_dict()

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, LedgerEntryMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        original_currency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.original_currency, Unset):
            original_currency = self.original_currency.to_dict()

        related_token = self.related_token

        root_token = self.root_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "card_token": card_token,
                "created_time": created_time,
                "currency_code": currency_code,
                "detail_token": detail_token,
                "group": group,
                "id": id,
                "impact_time": impact_time,
                "memo": memo,
                "request_time": request_time,
                "status": status,
                "token": token,
                "type": type_,
            }
        )
        if detail_object is not UNSET:
            field_dict["detail_object"] = detail_object
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if original_currency is not UNSET:
            field_dict["original_currency"] = original_currency
        if related_token is not UNSET:
            field_dict["related_token"] = related_token
        if root_token is not UNSET:
            field_dict["root_token"] = root_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ledger_entry_detail_object import LedgerEntryDetailObject
        from ..models.ledger_entry_metadata_type_0 import LedgerEntryMetadataType0
        from ..models.original_currency import OriginalCurrency

        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        card_token = d.pop("card_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        detail_token = d.pop("detail_token")

        group = LedgerEntryGroup(d.pop("group"))

        id = d.pop("id")

        impact_time = datetime.datetime.fromisoformat(d.pop("impact_time"))

        memo = d.pop("memo")

        request_time = datetime.datetime.fromisoformat(d.pop("request_time"))

        status = LedgerEntryStatus(d.pop("status"))

        token = d.pop("token")

        type_ = d.pop("type")

        _detail_object = d.pop("detail_object", UNSET)
        detail_object: LedgerEntryDetailObject | Unset
        if isinstance(_detail_object, Unset):
            detail_object = UNSET
        else:
            detail_object = LedgerEntryDetailObject.from_dict(_detail_object)

        def _parse_metadata(data: object) -> LedgerEntryMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = LedgerEntryMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LedgerEntryMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        _original_currency = d.pop("original_currency", UNSET)
        original_currency: OriginalCurrency | Unset
        if isinstance(_original_currency, Unset):
            original_currency = UNSET
        else:
            original_currency = OriginalCurrency.from_dict(_original_currency)

        related_token = d.pop("related_token", UNSET)

        root_token = d.pop("root_token", UNSET)

        ledger_entry = cls(
            account_token=account_token,
            amount=amount,
            card_token=card_token,
            created_time=created_time,
            currency_code=currency_code,
            detail_token=detail_token,
            group=group,
            id=id,
            impact_time=impact_time,
            memo=memo,
            request_time=request_time,
            status=status,
            token=token,
            type_=type_,
            detail_object=detail_object,
            metadata=metadata,
            original_currency=original_currency,
            related_token=related_token,
            root_token=root_token,
        )

        ledger_entry.additional_properties = d
        return ledger_entry

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
