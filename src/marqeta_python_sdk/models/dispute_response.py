from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dispute_category import DisputeCategory
from ..models.dispute_status import DisputeStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DisputeResponse")


@_attrs_define
class DisputeResponse:
    """Information about a transaction dispute response.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the dispute was created.
        amount (float): Amount of the dispute.
        category (DisputeCategory): Category to which the dispute belongs.
        created_time (datetime.datetime): Date and time when the dispute was created on Marqeta's credit platform, in
            UTC.
        ledger_entry_token (str): Unique identifier of the journal entry (`authorization.clearing` type only) in
            dispute.
        status (DisputeStatus): Status of the dispute.

            * `ACTIVE` - The dispute is active and awaiting resolution.
            * `REVERSED` - The dispute has been reversed and is no longer active.
            * `AH_WON` - The account holder won the dispute.
            * `AH_LOST` - The account holder lost the dispute.
        token (str): Unique identifier of the dispute.
        updated_time (datetime.datetime): Date and time when the dispute was last updated on Marqeta's credit platform,
            in UTC.
        notes (str | Unset): Additional information on the dispute (for example, a reason for the dispute).
        resolved_at (datetime.datetime | Unset): Date and time when the dispute was resolved and no longer in `ACTIVE`
            status.
    """

    account_token: str
    amount: float
    category: DisputeCategory
    created_time: datetime.datetime
    ledger_entry_token: str
    status: DisputeStatus
    token: str
    updated_time: datetime.datetime
    notes: str | Unset = UNSET
    resolved_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        amount = self.amount

        category = self.category.value

        created_time = self.created_time.isoformat()

        ledger_entry_token = self.ledger_entry_token

        status = self.status.value

        token = self.token

        updated_time = self.updated_time.isoformat()

        notes = self.notes

        resolved_at: str | Unset = UNSET
        if not isinstance(self.resolved_at, Unset):
            resolved_at = self.resolved_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "category": category,
                "created_time": created_time,
                "ledger_entry_token": ledger_entry_token,
                "status": status,
                "token": token,
                "updated_time": updated_time,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes
        if resolved_at is not UNSET:
            field_dict["resolved_at"] = resolved_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        category = DisputeCategory(d.pop("category"))

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        ledger_entry_token = d.pop("ledger_entry_token")

        status = DisputeStatus(d.pop("status"))

        token = d.pop("token")

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        notes = d.pop("notes", UNSET)

        _resolved_at = d.pop("resolved_at", UNSET)
        resolved_at: datetime.datetime | Unset
        if isinstance(_resolved_at, Unset):
            resolved_at = UNSET
        else:
            resolved_at = datetime.datetime.fromisoformat(_resolved_at)

        dispute_response = cls(
            account_token=account_token,
            amount=amount,
            category=category,
            created_time=created_time,
            ledger_entry_token=ledger_entry_token,
            status=status,
            token=token,
            updated_time=updated_time,
            notes=notes,
            resolved_at=resolved_at,
        )

        dispute_response.additional_properties = d
        return dispute_response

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
