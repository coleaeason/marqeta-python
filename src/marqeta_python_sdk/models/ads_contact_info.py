from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_contact_info_type import AdsContactInfoType

T = TypeVar("T", bound="AdsContactInfo")


@_attrs_define
class AdsContactInfo:
    """Contact information in the Alias Directory Service (ADS) profile.

    This array is returned if the Visa Alias' contact information details exist.

        Attributes:
            type_ (AdsContactInfoType): Type of contact information in the Alias Directory Service (ADS) profile.
            value (str): Contact information value, which is the email address or phone number.
    """

    type_: AdsContactInfoType
    value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = AdsContactInfoType(d.pop("type"))

        value = d.pop("value")

        ads_contact_info = cls(
            type_=type_,
            value=value,
        )

        ads_contact_info.additional_properties = d
        return ads_contact_info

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
