from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressVerification")


@_attrs_define
class AddressVerification:
    """Contains address verification information.

    Attributes:
        name (str | Unset): Name of the cardholder.
        postal_code (str | Unset): Postal code.
        street_address (str | Unset): Street address provided by the cardholder.
        zip_ (str | Unset): United States ZIP code.
    """

    name: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    street_address: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        postal_code = self.postal_code

        street_address = self.street_address

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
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
        name = d.pop("name", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        street_address = d.pop("street_address", UNSET)

        zip_ = d.pop("zip", UNSET)

        address_verification = cls(
            name=name,
            postal_code=postal_code,
            street_address=street_address,
            zip_=zip_,
        )

        address_verification.additional_properties = d
        return address_verification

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
