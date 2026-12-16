from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MerchantScope")


@_attrs_define
class MerchantScope:
    """Defines the group of merchants to which the velocity control applies.

    Populate no more than one field of the `merchant_scope` object.
    If no fields are populated, the velocity control applies to all merchants.

        Attributes:
            mcc (str | Unset): Merchant Category Code (MCC).
                Identifies the type of products or services provided by the merchant.

                Enter a value to control spending on a particular type of product or service.
            mcc_group (str | Unset): Token identifying a group of MCCs.
                Enter a value to control spending on a group of product or service types.

                Send a `GET` request to `/mccgroups` to retrieve MCC group tokens.
            mid (str | Unset): Merchant identifier (MID).
                Identifies a specific merchant.

                Enter a value to control spending with a particular merchant.
    """

    mcc: str | Unset = UNSET
    mcc_group: str | Unset = UNSET
    mid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mcc = self.mcc

        mcc_group = self.mcc_group

        mid = self.mid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mcc is not UNSET:
            field_dict["mcc"] = mcc
        if mcc_group is not UNSET:
            field_dict["mcc_group"] = mcc_group
        if mid is not UNSET:
            field_dict["mid"] = mid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mcc = d.pop("mcc", UNSET)

        mcc_group = d.pop("mcc_group", UNSET)

        mid = d.pop("mid", UNSET)

        merchant_scope = cls(
            mcc=mcc,
            mcc_group=mcc_group,
            mid=mid,
        )

        merchant_scope.additional_properties = d
        return merchant_scope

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
