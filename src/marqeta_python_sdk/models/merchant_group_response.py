from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MerchantGroupResponse")


@_attrs_define
class MerchantGroupResponse:
    """
    Attributes:
        active (bool | Unset):  Default: False.
        created_time (datetime.datetime | Unset):
        last_modified_time (datetime.datetime | Unset):
        mids (list[str] | Unset):
        name (str | Unset):
        token (str | Unset):
    """

    active: bool | Unset = False
    created_time: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    mids: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        mids: list[str] | Unset = UNSET
        if not isinstance(self.mids, Unset):
            mids = self.mids

        name = self.name

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if mids is not UNSET:
            field_dict["mids"] = mids
        if name is not UNSET:
            field_dict["name"] = name
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        mids = cast(list[str], d.pop("mids", UNSET))

        name = d.pop("name", UNSET)

        token = d.pop("token", UNSET)

        merchant_group_response = cls(
            active=active,
            created_time=created_time,
            last_modified_time=last_modified_time,
            mids=mids,
            name=name,
            token=token,
        )

        merchant_group_response.additional_properties = d
        return merchant_group_response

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
