from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_adjustment_response_reason import AccountAdjustmentResponseReason
from ..models.account_adjustment_response_source_account_type import AccountAdjustmentResponseSourceAccountType
from ..models.account_adjustment_response_type import AccountAdjustmentResponseType
from ..models.currency_code import CurrencyCode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_adjustment_response_adjustment_detail_object_type_0 import (
        AccountAdjustmentResponseAdjustmentDetailObjectType0,
    )
    from ..models.account_adjustment_response_related_detail_object_type_0 import (
        AccountAdjustmentResponseRelatedDetailObjectType0,
    )


T = TypeVar("T", bound="AccountAdjustmentResponse")


@_attrs_define
class AccountAdjustmentResponse:
    """Contains information returned for account adjustment.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the adjustment was made.
        amount (float): Amount of the adjustment.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        description (str): Description of the adjustment.
        reason (AccountAdjustmentResponseReason): Reason for the adjustment.

            * `DISPUTE` - The adjustment occurred because a dispute was initiated.
            * `DISPUTE_RESOLUTION` - The adjustment occurred because of the result of a dispute resolution.
            * `RETURNED_OR_CANCELED_PAYMENT` - The adjustment occurred because a payment was returned or canceled.
            * `OTHER` - Any other reason the adjustment occurred. For example, a waived fee.
        source_account_type (AccountAdjustmentResponseSourceAccountType): The source account type.
        token (str): Unique identifier of the adjustment.

            If in the `detail_object`, unique identifier of the detail object.
        type_ (AccountAdjustmentResponseType): Type of adjustment.

            The adjustment is made on its correlating amount (for example, purchase adjustments are made on purchase
            amounts).
            You can use general adjustments for standalone adjustments made on the credit account balance itself, which
            includes account write-offs, credits, and more.
        adjustment_detail_object (AccountAdjustmentResponseAdjustmentDetailObjectType0 | None | Unset): Contains the
            adjustment's full details.

            The fields returned in this object depend on the adjustment type.

            Interest returns interest details.
            For the specific fields returned, see the `detail_object` fields marked "Returned for interest journal entries"
            in the <</core-api/credit-account-journal-entries#getAccountJournalEntry, account journal entry response
            fields>>.

            Disputes return dispute details.
            For the specific fields returned, see the <</core-api/credit-account-disputes#retrieveDispute, dispute response
            fields>>.
        created_time (datetime.datetime | Unset): Date and time when the account adjustment was applied, in UTC.
        detail_token (None | str | Unset): Unique identifier of the adjustment detail.
            For example, the token of the dispute, the interest charge, or the returned payment that prompted the
            adjustment.

            Returned when the system automatically applies an adjustment.
        external_adjustment_id (None | Unset | UUID): Unique identifier you provide of an associated external adjustment
            that exists outside Marqeta's credit platform.
        note (None | str | Unset): Additional information on the adjustment.
        original_ledger_entry_token (UUID | Unset): Unique identifier of the original journal entry needing the
            adjustment.
        related_detail_object (AccountAdjustmentResponseRelatedDetailObjectType0 | None | Unset): Contains full details
            of the related dispute or returned payment.

            The fields returned in this object depend on whether a dispute or returned payment led to the interest
            adjustment.
            A dispute returns dispute details; a returned payment returns payment details.

            For more on the dispute details returned, see the <</core-api/credit-account-disputes#retrieveDispute, dispute
            response fields>>.

            For more on the returned payment details returned, see the <</core-api/credit-account-payments#retrievePayment,
            payment response fields>>.

            This field is returned for interest adjustments only.
        related_detail_token (None | str | Unset): Unique identifier of the dispute or returned payment that prompted
            the interest adjustment.

            This field is returned for interest adjustments only.
    """

    account_token: str
    amount: float
    currency_code: CurrencyCode
    description: str
    reason: AccountAdjustmentResponseReason
    source_account_type: AccountAdjustmentResponseSourceAccountType
    token: str
    type_: AccountAdjustmentResponseType
    adjustment_detail_object: AccountAdjustmentResponseAdjustmentDetailObjectType0 | None | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    detail_token: None | str | Unset = UNSET
    external_adjustment_id: None | Unset | UUID = UNSET
    note: None | str | Unset = UNSET
    original_ledger_entry_token: UUID | Unset = UNSET
    related_detail_object: AccountAdjustmentResponseRelatedDetailObjectType0 | None | Unset = UNSET
    related_detail_token: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.account_adjustment_response_adjustment_detail_object_type_0 import (
            AccountAdjustmentResponseAdjustmentDetailObjectType0,
        )
        from ..models.account_adjustment_response_related_detail_object_type_0 import (
            AccountAdjustmentResponseRelatedDetailObjectType0,
        )

        account_token = self.account_token

        amount = self.amount

        currency_code = self.currency_code.value

        description = self.description

        reason = self.reason.value

        source_account_type = self.source_account_type.value

        token = self.token

        type_ = self.type_.value

        adjustment_detail_object: dict[str, Any] | None | Unset
        if isinstance(self.adjustment_detail_object, Unset):
            adjustment_detail_object = UNSET
        elif isinstance(self.adjustment_detail_object, AccountAdjustmentResponseAdjustmentDetailObjectType0):
            adjustment_detail_object = self.adjustment_detail_object.to_dict()
        else:
            adjustment_detail_object = self.adjustment_detail_object

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        detail_token: None | str | Unset
        if isinstance(self.detail_token, Unset):
            detail_token = UNSET
        else:
            detail_token = self.detail_token

        external_adjustment_id: None | str | Unset
        if isinstance(self.external_adjustment_id, Unset):
            external_adjustment_id = UNSET
        elif isinstance(self.external_adjustment_id, UUID):
            external_adjustment_id = str(self.external_adjustment_id)
        else:
            external_adjustment_id = self.external_adjustment_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        original_ledger_entry_token: str | Unset = UNSET
        if not isinstance(self.original_ledger_entry_token, Unset):
            original_ledger_entry_token = str(self.original_ledger_entry_token)

        related_detail_object: dict[str, Any] | None | Unset
        if isinstance(self.related_detail_object, Unset):
            related_detail_object = UNSET
        elif isinstance(self.related_detail_object, AccountAdjustmentResponseRelatedDetailObjectType0):
            related_detail_object = self.related_detail_object.to_dict()
        else:
            related_detail_object = self.related_detail_object

        related_detail_token: None | str | Unset
        if isinstance(self.related_detail_token, Unset):
            related_detail_token = UNSET
        else:
            related_detail_token = self.related_detail_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "currency_code": currency_code,
                "description": description,
                "reason": reason,
                "source_account_type": source_account_type,
                "token": token,
                "type": type_,
            }
        )
        if adjustment_detail_object is not UNSET:
            field_dict["adjustment_detail_object"] = adjustment_detail_object
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if detail_token is not UNSET:
            field_dict["detail_token"] = detail_token
        if external_adjustment_id is not UNSET:
            field_dict["external_adjustment_id"] = external_adjustment_id
        if note is not UNSET:
            field_dict["note"] = note
        if original_ledger_entry_token is not UNSET:
            field_dict["original_ledger_entry_token"] = original_ledger_entry_token
        if related_detail_object is not UNSET:
            field_dict["related_detail_object"] = related_detail_object
        if related_detail_token is not UNSET:
            field_dict["related_detail_token"] = related_detail_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_adjustment_response_adjustment_detail_object_type_0 import (
            AccountAdjustmentResponseAdjustmentDetailObjectType0,
        )
        from ..models.account_adjustment_response_related_detail_object_type_0 import (
            AccountAdjustmentResponseRelatedDetailObjectType0,
        )

        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        reason = AccountAdjustmentResponseReason(d.pop("reason"))

        source_account_type = AccountAdjustmentResponseSourceAccountType(d.pop("source_account_type"))

        token = d.pop("token")

        type_ = AccountAdjustmentResponseType(d.pop("type"))

        def _parse_adjustment_detail_object(
            data: object,
        ) -> AccountAdjustmentResponseAdjustmentDetailObjectType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                adjustment_detail_object_type_0 = AccountAdjustmentResponseAdjustmentDetailObjectType0.from_dict(data)

                return adjustment_detail_object_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountAdjustmentResponseAdjustmentDetailObjectType0 | None | Unset, data)

        adjustment_detail_object = _parse_adjustment_detail_object(d.pop("adjustment_detail_object", UNSET))

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        def _parse_detail_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail_token = _parse_detail_token(d.pop("detail_token", UNSET))

        def _parse_external_adjustment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                external_adjustment_id_type_0 = UUID(data)

                return external_adjustment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        external_adjustment_id = _parse_external_adjustment_id(d.pop("external_adjustment_id", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        _original_ledger_entry_token = d.pop("original_ledger_entry_token", UNSET)
        original_ledger_entry_token: UUID | Unset
        if isinstance(_original_ledger_entry_token, Unset):
            original_ledger_entry_token = UNSET
        else:
            original_ledger_entry_token = UUID(_original_ledger_entry_token)

        def _parse_related_detail_object(
            data: object,
        ) -> AccountAdjustmentResponseRelatedDetailObjectType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                related_detail_object_type_0 = AccountAdjustmentResponseRelatedDetailObjectType0.from_dict(data)

                return related_detail_object_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountAdjustmentResponseRelatedDetailObjectType0 | None | Unset, data)

        related_detail_object = _parse_related_detail_object(d.pop("related_detail_object", UNSET))

        def _parse_related_detail_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        related_detail_token = _parse_related_detail_token(d.pop("related_detail_token", UNSET))

        account_adjustment_response = cls(
            account_token=account_token,
            amount=amount,
            currency_code=currency_code,
            description=description,
            reason=reason,
            source_account_type=source_account_type,
            token=token,
            type_=type_,
            adjustment_detail_object=adjustment_detail_object,
            created_time=created_time,
            detail_token=detail_token,
            external_adjustment_id=external_adjustment_id,
            note=note,
            original_ledger_entry_token=original_ledger_entry_token,
            related_detail_object=related_detail_object,
            related_detail_token=related_detail_token,
        )

        account_adjustment_response.additional_properties = d
        return account_adjustment_response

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
