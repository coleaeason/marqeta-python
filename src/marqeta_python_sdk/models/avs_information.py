from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AvsInformation")


@_attrs_define
class AvsInformation:
    """Contains address verification information.

    Attributes:
        postal_code (str | Unset): Postal code of the address.
        street_address (str | Unset): Street name and number of the address.
        zip_ (str | Unset): United States ZIP code of the address.
    """

    postal_code: str | Unset = UNSET
    street_address: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        postal_code = self.postal_code

        street_address = self.street_address

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if street_address is not UNSET:
            field_dict["street_address"] = street_address
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        postal_code = d.pop("postal_code", UNSET)

        street_address = d.pop("street_address", UNSET)

        zip_ = d.pop("zip", UNSET)

        avs_information = cls(
            postal_code=postal_code,
            street_address=street_address,
            zip_=zip_,
        )

        avs_information.additional_properties = d
        return avs_information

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
