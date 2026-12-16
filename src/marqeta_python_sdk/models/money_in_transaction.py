from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MoneyInTransaction")


@_attrs_define
class MoneyInTransaction:
    """Defines the original credit transaction (OCT) types that are subject to velocity control.
    Your request can contain either a `money_in_transaction` object or the `include_credits` field, not both.

        Attributes:
            include_credits_types (list[str] | Unset): Specifies the types of credits to include in the original credit
                transaction (OCT).
            include_network_load_types (list[str] | Unset): Indicates whether or not cash and check network load
                transactions will be subject to velocity control.
    """

    include_credits_types: list[str] | Unset = UNSET
    include_network_load_types: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        include_credits_types: list[str] | Unset = UNSET
        if not isinstance(self.include_credits_types, Unset):
            include_credits_types = self.include_credits_types

        include_network_load_types: list[str] | Unset = UNSET
        if not isinstance(self.include_network_load_types, Unset):
            include_network_load_types = self.include_network_load_types

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if include_credits_types is not UNSET:
            field_dict["include_credits_types"] = include_credits_types
        if include_network_load_types is not UNSET:
            field_dict["include_network_load_types"] = include_network_load_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        include_credits_types = cast(list[str], d.pop("include_credits_types", UNSET))

        include_network_load_types = cast(list[str], d.pop("include_network_load_types", UNSET))

        money_in_transaction = cls(
            include_credits_types=include_credits_types,
            include_network_load_types=include_network_load_types,
        )

        money_in_transaction.additional_properties = d
        return money_in_transaction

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
