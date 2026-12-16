from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthControlMerchantScope")


@_attrs_define
class AuthControlMerchantScope:
    """
    Attributes:
        mcc (str | Unset): 4 char max
        mcc_group (str | Unset): 36 char max
        merchant_group_token (str | Unset): 36 char max
        mid (str | Unset): 36 char max
    """

    mcc: str | Unset = UNSET
    mcc_group: str | Unset = UNSET
    merchant_group_token: str | Unset = UNSET
    mid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mcc = self.mcc

        mcc_group = self.mcc_group

        merchant_group_token = self.merchant_group_token

        mid = self.mid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mcc is not UNSET:
            field_dict["mcc"] = mcc
        if mcc_group is not UNSET:
            field_dict["mcc_group"] = mcc_group
        if merchant_group_token is not UNSET:
            field_dict["merchant_group_token"] = merchant_group_token
        if mid is not UNSET:
            field_dict["mid"] = mid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mcc = d.pop("mcc", UNSET)

        mcc_group = d.pop("mcc_group", UNSET)

        merchant_group_token = d.pop("merchant_group_token", UNSET)

        mid = d.pop("mid", UNSET)

        auth_control_merchant_scope = cls(
            mcc=mcc,
            mcc_group=mcc_group,
            merchant_group_token=merchant_group_token,
            mid=mid,
        )

        auth_control_merchant_scope.additional_properties = d
        return auth_control_merchant_scope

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
