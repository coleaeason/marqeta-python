from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealTimeFeeGroupRequest")


@_attrs_define
class RealTimeFeeGroupRequest:
    """
    Attributes:
        active (bool | Unset): Indicates whether the real-time fee group is active. Default: True.
        fee_tokens (list[str] | Unset): Specifies the fees in this real-time fee group.
            Send a `GET` request to `/fees` to retrieve fee resources tokens.

            No two fees in the group can be applicable to the same transaction type (in other words, each fee must have a
            different value for its `real_time_assessment.transaction_type` field).
        name (str | Unset): Descriptive name for the real-time fee group.
    """

    active: bool | Unset = True
    fee_tokens: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        fee_tokens: list[str] | Unset = UNSET
        if not isinstance(self.fee_tokens, Unset):
            fee_tokens = self.fee_tokens

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if fee_tokens is not UNSET:
            field_dict["fee_tokens"] = fee_tokens
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active", UNSET)

        fee_tokens = cast(list[str], d.pop("fee_tokens", UNSET))

        name = d.pop("name", UNSET)

        real_time_fee_group_request = cls(
            active=active,
            fee_tokens=fee_tokens,
            name=name,
        )

        real_time_fee_group_request.additional_properties = d
        return real_time_fee_group_request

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
