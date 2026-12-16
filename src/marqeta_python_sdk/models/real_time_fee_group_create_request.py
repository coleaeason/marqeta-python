from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealTimeFeeGroupCreateRequest")


@_attrs_define
class RealTimeFeeGroupCreateRequest:
    """
    Attributes:
        name (str): Descriptive name for the real-time fee group.
        active (bool | Unset): Indicates whether the real-time fee group is active. Default: True.
        fee_tokens (list[str] | Unset): Unique identifiers of the fees in this real-time fee group.
            Send a `GET` request to `/fees` to retrieve fee resource tokens.

            No two fees in the group can be applicable to the same transaction type (in other words, each fee must have a
            different value for its `real_time_assessment.transaction_type` field).
        token (str | Unset): Unique identifier of the real-time fee group.

            If you do not include a token, the system will generate one automatically.
            This token is necessary for use in other API calls, so we recommend that rather than let the system generate
            one, you use a simple string that is easy to remember.
            This value cannot be updated.
    """

    name: str
    active: bool | Unset = True
    fee_tokens: list[str] | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        active = self.active

        fee_tokens: list[str] | Unset = UNSET
        if not isinstance(self.fee_tokens, Unset):
            fee_tokens = self.fee_tokens

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if fee_tokens is not UNSET:
            field_dict["fee_tokens"] = fee_tokens
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        active = d.pop("active", UNSET)

        fee_tokens = cast(list[str], d.pop("fee_tokens", UNSET))

        token = d.pop("token", UNSET)

        real_time_fee_group_create_request = cls(
            name=name,
            active=active,
            fee_tokens=fee_tokens,
            token=token,
        )

        real_time_fee_group_create_request.additional_properties = d
        return real_time_fee_group_create_request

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
