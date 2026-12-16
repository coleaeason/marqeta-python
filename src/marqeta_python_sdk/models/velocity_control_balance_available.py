from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VelocityControlBalanceAvailable")


@_attrs_define
class VelocityControlBalanceAvailable:
    """
    Attributes:
        amount (float | Unset): Amount of money remaining for the user.
            This value is returned only if the user has a limit on the amount of money.
        days_remaining (int | Unset): Number of days remaining for the user.
            This value is returned only if the user has a limit on the number of days.
        uses (int | Unset): Number of uses remaining for the user.
            This value is returned only if the user has a limit on the number of uses.
    """

    amount: float | Unset = UNSET
    days_remaining: int | Unset = UNSET
    uses: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        days_remaining = self.days_remaining

        uses = self.uses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if days_remaining is not UNSET:
            field_dict["days_remaining"] = days_remaining
        if uses is not UNSET:
            field_dict["uses"] = uses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        days_remaining = d.pop("days_remaining", UNSET)

        uses = d.pop("uses", UNSET)

        velocity_control_balance_available = cls(
            amount=amount,
            days_remaining=days_remaining,
            uses=uses,
        )

        velocity_control_balance_available.additional_properties = d
        return velocity_control_balance_available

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
