from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CalculatedBalanceResponse")


@_attrs_define
class CalculatedBalanceResponse:
    """
    Attributes:
        available_credit (float | Unset): the latest balance of the account from the migrated program
        current_balance (float | Unset): the latest balance of the account from the migrated program
    """

    available_credit: float | Unset = UNSET
    current_balance: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_credit = self.available_credit

        current_balance = self.current_balance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available_credit is not UNSET:
            field_dict["available_credit"] = available_credit
        if current_balance is not UNSET:
            field_dict["current_balance"] = current_balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available_credit = d.pop("available_credit", UNSET)

        current_balance = d.pop("current_balance", UNSET)

        calculated_balance_response = cls(
            available_credit=available_credit,
            current_balance=current_balance,
        )

        calculated_balance_response.additional_properties = d
        return calculated_balance_response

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
