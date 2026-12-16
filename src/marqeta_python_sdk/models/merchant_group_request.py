from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MerchantGroupRequest")


@_attrs_define
class MerchantGroupRequest:
    """
    Attributes:
        name (str):
        active (bool | Unset):  Default: False.
        mids (list[str] | Unset):
        token (str | Unset):
    """

    name: str
    active: bool | Unset = False
    mids: list[str] | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        active = self.active

        mids: list[str] | Unset = UNSET
        if not isinstance(self.mids, Unset):
            mids = self.mids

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
        if mids is not UNSET:
            field_dict["mids"] = mids
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        active = d.pop("active", UNSET)

        mids = cast(list[str], d.pop("mids", UNSET))

        token = d.pop("token", UNSET)

        merchant_group_request = cls(
            name=name,
            active=active,
            mids=mids,
            token=token,
        )

        merchant_group_request.additional_properties = d
        return merchant_group_request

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
