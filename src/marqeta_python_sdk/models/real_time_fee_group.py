from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealTimeFeeGroup")


@_attrs_define
class RealTimeFeeGroup:
    """Contains information about a real-time fee group.

    Attributes:
        active (bool): Indicates whether the real-time fee group is active. Default: False.
        name (str): Descriptive name for the real-time fee group.
        token (str): Unique identifier of the real-time fee group.
        created_time (datetime.datetime | Unset): Date and time when the real-time fee group was created, in UTC.
        fee_tokens (list[str] | Unset): Specifies the fees in this real-time fee group.
        last_modified_time (datetime.datetime | Unset): Date and time when the real-time fee group was last modified, in
            UTC.
    """

    name: str
    token: str
    active: bool = False
    created_time: datetime.datetime | Unset = UNSET
    fee_tokens: list[str] | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        name = self.name

        token = self.token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        fee_tokens: list[str] | Unset = UNSET
        if not isinstance(self.fee_tokens, Unset):
            fee_tokens = self.fee_tokens

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "active": active,
                "name": name,
                "token": token,
            }
        )
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if fee_tokens is not UNSET:
            field_dict["fee_tokens"] = fee_tokens
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        name = d.pop("name")

        token = d.pop("token")

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        fee_tokens = cast(list[str], d.pop("fee_tokens", UNSET))

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        real_time_fee_group = cls(
            active=active,
            name=name,
            token=token,
            created_time=created_time,
            fee_tokens=fee_tokens,
            last_modified_time=last_modified_time,
        )

        real_time_fee_group.additional_properties = d
        return real_time_fee_group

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
