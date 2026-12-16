from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_adjustment_req_reason import AccountAdjustmentReqReason
from ..models.account_adjustment_req_source_account_type import AccountAdjustmentReqSourceAccountType
from ..models.currency_code import CurrencyCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountAdjustmentReq")


@_attrs_define
class AccountAdjustmentReq:
    """Contains information relevant to creating an account adjustment.

    Attributes:
        amount (float): Amount of the adjustment.

            Value must be negative if `original_ledger_entry_token` is not passed.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        description (str): Description of the adjustment.
        external_adjustment_id (UUID | Unset): Unique identifier you provide of an associated external adjustment that
            exists outside Marqeta's credit platform.
        note (str | Unset): Additional information on the adjustment.
        original_ledger_entry_token (UUID | Unset): Unique identifier of the original journal entry needing the
            adjustment.

            Required when adjusting an existing journal entry.
        reason (AccountAdjustmentReqReason | Unset): Reason for the adjustment.

            * `DISPUTE` - The adjustment occurred because a dispute was initiated.
            * `DISPUTE_RESOLUTION` - The adjustment occurred because of the result of a dispute resolution.
            * `RETURNED_OR_CANCELED_PAYMENT` - The adjustment occurred because a payment was returned or canceled.
            * `OTHER` - Any other reason the adjustment occurred. For example, a waived fee or account write-off.
        source_account_type (AccountAdjustmentReqSourceAccountType | Unset): The source account type.
        token (str | Unset): Unique identifier of the adjustment.
    """

    amount: float
    currency_code: CurrencyCode
    description: str
    external_adjustment_id: UUID | Unset = UNSET
    note: str | Unset = UNSET
    original_ledger_entry_token: UUID | Unset = UNSET
    reason: AccountAdjustmentReqReason | Unset = UNSET
    source_account_type: AccountAdjustmentReqSourceAccountType | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code.value

        description = self.description

        external_adjustment_id: str | Unset = UNSET
        if not isinstance(self.external_adjustment_id, Unset):
            external_adjustment_id = str(self.external_adjustment_id)

        note = self.note

        original_ledger_entry_token: str | Unset = UNSET
        if not isinstance(self.original_ledger_entry_token, Unset):
            original_ledger_entry_token = str(self.original_ledger_entry_token)

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        source_account_type: str | Unset = UNSET
        if not isinstance(self.source_account_type, Unset):
            source_account_type = self.source_account_type.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "description": description,
            }
        )
        if external_adjustment_id is not UNSET:
            field_dict["external_adjustment_id"] = external_adjustment_id
        if note is not UNSET:
            field_dict["note"] = note
        if original_ledger_entry_token is not UNSET:
            field_dict["original_ledger_entry_token"] = original_ledger_entry_token
        if reason is not UNSET:
            field_dict["reason"] = reason
        if source_account_type is not UNSET:
            field_dict["source_account_type"] = source_account_type
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        _external_adjustment_id = d.pop("external_adjustment_id", UNSET)
        external_adjustment_id: UUID | Unset
        if isinstance(_external_adjustment_id, Unset):
            external_adjustment_id = UNSET
        else:
            external_adjustment_id = UUID(_external_adjustment_id)

        note = d.pop("note", UNSET)

        _original_ledger_entry_token = d.pop("original_ledger_entry_token", UNSET)
        original_ledger_entry_token: UUID | Unset
        if isinstance(_original_ledger_entry_token, Unset):
            original_ledger_entry_token = UNSET
        else:
            original_ledger_entry_token = UUID(_original_ledger_entry_token)

        _reason = d.pop("reason", UNSET)
        reason: AccountAdjustmentReqReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = AccountAdjustmentReqReason(_reason)

        _source_account_type = d.pop("source_account_type", UNSET)
        source_account_type: AccountAdjustmentReqSourceAccountType | Unset
        if isinstance(_source_account_type, Unset):
            source_account_type = UNSET
        else:
            source_account_type = AccountAdjustmentReqSourceAccountType(_source_account_type)

        token = d.pop("token", UNSET)

        account_adjustment_req = cls(
            amount=amount,
            currency_code=currency_code,
            description=description,
            external_adjustment_id=external_adjustment_id,
            note=note,
            original_ledger_entry_token=original_ledger_entry_token,
            reason=reason,
            source_account_type=source_account_type,
            token=token,
        )

        account_adjustment_req.additional_properties = d
        return account_adjustment_req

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
