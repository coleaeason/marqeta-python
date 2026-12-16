from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dispute_category import DisputeCategory
from ..types import UNSET, Unset

T = TypeVar("T", bound="DisputeCreateReq")


@_attrs_define
class DisputeCreateReq:
    """Information about a transaction dispute creation request.

    Attributes:
        amount (float): Amount of the dispute.
            Max value is equal to the value of the original transaction.
        category (DisputeCategory): Category to which the dispute belongs.
        ledger_entry_token (str): Unique identifier of the journal entry (`authorization.clearing` type only) in
            dispute.
        notes (str | Unset): Additional information on the dispute (for example, a reason for the dispute).
        token (str | Unset): Unique identifier of the dispute.
    """

    amount: float
    category: DisputeCategory
    ledger_entry_token: str
    notes: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        category = self.category.value

        ledger_entry_token = self.ledger_entry_token

        notes = self.notes

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "category": category,
                "ledger_entry_token": ledger_entry_token,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        category = DisputeCategory(d.pop("category"))

        ledger_entry_token = d.pop("ledger_entry_token")

        notes = d.pop("notes", UNSET)

        token = d.pop("token", UNSET)

        dispute_create_req = cls(
            amount=amount,
            category=category,
            ledger_entry_token=ledger_entry_token,
            notes=notes,
            token=token,
        )

        dispute_create_req.additional_properties = d
        return dispute_create_req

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
