from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_alias_inquiry_filter_field import AdsAliasInquiryFilterField
from ..types import UNSET, Unset

T = TypeVar("T", bound="AdsAliasInquiryFilter")


@_attrs_define
class AdsAliasInquiryFilter:
    """Field and/or value filter to check the availability of the Visa Alias.

    Attributes:
        field (AdsAliasInquiryFilterField | Unset): Fields used to filter the Visa Aliases.
        value (list[str] | Unset): Values used to filter the Visa Aliases.
            Visa Alias values are either an email address or phone number.
    """

    field: AdsAliasInquiryFilterField | Unset = UNSET
    value: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field: str | Unset = UNSET
        if not isinstance(self.field, Unset):
            field = self.field.value

        value: list[str] | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field is not UNSET:
            field_dict["field"] = field
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _field = d.pop("field", UNSET)
        field: AdsAliasInquiryFilterField | Unset
        if isinstance(_field, Unset):
            field = UNSET
        else:
            field = AdsAliasInquiryFilterField(_field)

        value = cast(list[str], d.pop("value", UNSET))

        ads_alias_inquiry_filter = cls(
            field=field,
            value=value,
        )

        ads_alias_inquiry_filter.additional_properties = d
        return ads_alias_inquiry_filter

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
