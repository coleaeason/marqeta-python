from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Available")


@_attrs_define
class Available:
    """Specifies the available balances of the velocity controls associated with a user.

    This object is not returned if the velocity control window is `TRANSACTION`, because available balances do not apply
    to single-transaction velocity windows.

        Attributes:
            amount (float): Total amount of spend remaining in the velocity control.
            uses (int): Number of uses remaining in the velocity control. Default: 0.
            days_remaining (int | Unset): Number of days remaining in the velocity control time window.
    """

    amount: float
    uses: int = 0
    days_remaining: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        uses = self.uses

        days_remaining = self.days_remaining

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "uses": uses,
            }
        )
        if days_remaining is not UNSET:
            field_dict["days_remaining"] = days_remaining

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        uses = d.pop("uses")

        days_remaining = d.pop("days_remaining", UNSET)

        available = cls(
            amount=amount,
            uses=uses,
            days_remaining=days_remaining,
        )

        available.additional_properties = d
        return available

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
