from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.journal_entry_group import JournalEntryGroup
from ..models.journal_entry_status import JournalEntryStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.journal_entry_detail_object import JournalEntryDetailObject
    from ..models.journal_entry_metadata_type_0 import JournalEntryMetadataType0
    from ..models.original_currency import OriginalCurrency


T = TypeVar("T", bound="JournalEntry")


@_attrs_define
class JournalEntry:
    """Contains information about a journal entry.

    Attributes:
        account_token (str): Unique identifier of the credit account associated with the credit card used to make the
            journal entry.
        amount (float): Amount of the journal entry.
        created_time (datetime.datetime): Date and time when the journal entry was created on Marqeta's credit platform,
            in UTC.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        detail_token (str): Unique identifier of the journal entry's full details.
        group (JournalEntryGroup): Group to which the journal entry belongs.
        id (str): Eight-digit numeric identifier of the journal entry, an alternate identifier to the UUID that is
            useful for remembering and referencing.
        impact_time (datetime.datetime): Date and time when the journal entry impacts the account balance.

            For purchases, this is the time of the authorization.

            For purchase authorization clearings, this is the time when the transaction is settled.
        request_time (datetime.datetime): For purchases, the date and time of the authorization, which is when the user
            initiates the journal entry.

            For other journal entry groups, equivalent to `impact_time`.
        status (JournalEntryStatus): Status of the journal entry.
            This field is immutable and may not represent the current status.

            * `PENDING` - Transaction is pending and impacts the account balance.
            * `POSTED` - Transaction is posted and impacts the account balance.
            * `DECLINED` - Transaction was declined and does NOT impact the account balance. These entries are persisted
            with full details including metadata about the decline reason.
            * `ERROR` - Transaction encountered an error and does NOT impact the account balance. These entries are
            persisted with full details including metadata about the error.
            * `CLEARED` - Transaction was cleared (final state for certain transaction types).

            To view the current status of purchases, refunds, OCTs, and payments, see the `detail_object.state` field.
            Transactions that start in `PENDING` can transition to `CLEARED`, `DECLINED`, or `ERROR`.
            This transition of status is sent through webhook event notifications.

            Journal entries that are final transactions, such as clearings, start and remain in a `POSTED` state.

            *NOTE*:
            `CLEARED` status does not have an impact on the account balance and is only sent through webhook event
            notifications.
            For `CLEARED` status, `impact_time`, `request_time`, `created_time`, `token`, and `id` are returned blank.
        token (str): Unique identifier of the journal entry.
        type_ (str): Journal entry event type. Example: `authorization.clearing`.
        user_token (str): Unique identifier of the credit user.
        card_token (str | Unset): Unique identifier of the credit card used to make the journal entry.
        detail_object (JournalEntryDetailObject | Unset):
        memo (str | Unset): Merchant name or description for the journal entry. Example: Whole Foods Market.
        metadata (JournalEntryMetadataType0 | None | Unset): Contains key-value pairs with additional information about
            the journal entry.

            For `DECLINED` and `ERROR` status journal entries, this field contains diagnostic information extracted from the
            transaction gateway response:

            * `funding.gatewayLog.message` - Gateway decline or error message
            * `funding.gatewayLog.timedOut` - Whether the gateway request timed out ("true" or "false")
            * `funding.gateway.response.code` - Gateway HTTP response code
            * `funding.gateway.response.data.jitFunding.memo` - Additional context from JIT funding
            * `funding.gateway.response.data.jitFunding.declineReason` - Specific decline reason (e.g.,
            "INSUFFICIENT_FUNDS", "CARD_EXPIRED")

            This field is `null` for successful transactions with `PENDING` or `POSTED` status.
        original_currency (OriginalCurrency | Unset): Original Currency
        program_migration_time (datetime.datetime | Unset): Date and time when the journal entry was migrated to
            Marqeta's credit platform, in UTC. Null if not migrated.
        related_token (str | Unset): Unique identifier of the original journal entry.
            If the current journal entry is the original, this field is returned empty.
        root_token (str | Unset): Unique identifier of the root journal entry.
            If the current journal entry is the root, this field is returned empty.
    """

    account_token: str
    amount: float
    created_time: datetime.datetime
    currency_code: CurrencyCode
    detail_token: str
    group: JournalEntryGroup
    id: str
    impact_time: datetime.datetime
    request_time: datetime.datetime
    status: JournalEntryStatus
    token: str
    type_: str
    user_token: str
    card_token: str | Unset = UNSET
    detail_object: JournalEntryDetailObject | Unset = UNSET
    memo: str | Unset = UNSET
    metadata: JournalEntryMetadataType0 | None | Unset = UNSET
    original_currency: OriginalCurrency | Unset = UNSET
    program_migration_time: datetime.datetime | Unset = UNSET
    related_token: str | Unset = UNSET
    root_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.journal_entry_metadata_type_0 import JournalEntryMetadataType0

        account_token = self.account_token

        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code.value

        detail_token = self.detail_token

        group = self.group.value

        id = self.id

        impact_time = self.impact_time.isoformat()

        request_time = self.request_time.isoformat()

        status = self.status.value

        token = self.token

        type_ = self.type_

        user_token = self.user_token

        card_token = self.card_token

        detail_object: dict[str, Any] | Unset = UNSET
        if not isinstance(self.detail_object, Unset):
            detail_object = self.detail_object.to_dict()

        memo = self.memo

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, JournalEntryMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        original_currency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.original_currency, Unset):
            original_currency = self.original_currency.to_dict()

        program_migration_time: str | Unset = UNSET
        if not isinstance(self.program_migration_time, Unset):
            program_migration_time = self.program_migration_time.isoformat()

        related_token = self.related_token

        root_token = self.root_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "detail_token": detail_token,
                "group": group,
                "id": id,
                "impact_time": impact_time,
                "request_time": request_time,
                "status": status,
                "token": token,
                "type": type_,
                "user_token": user_token,
            }
        )
        if card_token is not UNSET:
            field_dict["card_token"] = card_token
        if detail_object is not UNSET:
            field_dict["detail_object"] = detail_object
        if memo is not UNSET:
            field_dict["memo"] = memo
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if original_currency is not UNSET:
            field_dict["original_currency"] = original_currency
        if program_migration_time is not UNSET:
            field_dict["program_migration_time"] = program_migration_time
        if related_token is not UNSET:
            field_dict["related_token"] = related_token
        if root_token is not UNSET:
            field_dict["root_token"] = root_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.journal_entry_detail_object import JournalEntryDetailObject
        from ..models.journal_entry_metadata_type_0 import JournalEntryMetadataType0
        from ..models.original_currency import OriginalCurrency

        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        detail_token = d.pop("detail_token")

        group = JournalEntryGroup(d.pop("group"))

        id = d.pop("id")

        impact_time = datetime.datetime.fromisoformat(d.pop("impact_time"))

        request_time = datetime.datetime.fromisoformat(d.pop("request_time"))

        status = JournalEntryStatus(d.pop("status"))

        token = d.pop("token")

        type_ = d.pop("type")

        user_token = d.pop("user_token")

        card_token = d.pop("card_token", UNSET)

        _detail_object = d.pop("detail_object", UNSET)
        detail_object: JournalEntryDetailObject | Unset
        if isinstance(_detail_object, Unset):
            detail_object = UNSET
        else:
            detail_object = JournalEntryDetailObject.from_dict(_detail_object)

        memo = d.pop("memo", UNSET)

        def _parse_metadata(data: object) -> JournalEntryMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = JournalEntryMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JournalEntryMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        _original_currency = d.pop("original_currency", UNSET)
        original_currency: OriginalCurrency | Unset
        if isinstance(_original_currency, Unset):
            original_currency = UNSET
        else:
            original_currency = OriginalCurrency.from_dict(_original_currency)

        _program_migration_time = d.pop("program_migration_time", UNSET)
        program_migration_time: datetime.datetime | Unset
        if isinstance(_program_migration_time, Unset):
            program_migration_time = UNSET
        else:
            program_migration_time = datetime.datetime.fromisoformat(_program_migration_time)

        related_token = d.pop("related_token", UNSET)

        root_token = d.pop("root_token", UNSET)

        journal_entry = cls(
            account_token=account_token,
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            detail_token=detail_token,
            group=group,
            id=id,
            impact_time=impact_time,
            request_time=request_time,
            status=status,
            token=token,
            type_=type_,
            user_token=user_token,
            card_token=card_token,
            detail_object=detail_object,
            memo=memo,
            metadata=metadata,
            original_currency=original_currency,
            program_migration_time=program_migration_time,
            related_token=related_token,
            root_token=root_token,
        )

        journal_entry.additional_properties = d
        return journal_entry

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
