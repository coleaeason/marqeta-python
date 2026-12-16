from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DigitalCommerceAuthenticationProgram")


@_attrs_define
class DigitalCommerceAuthenticationProgram:
    """
    Attributes:
        billing_address_line_1 (str | Unset):
        billing_address_line_2 (str | Unset):
        billing_building_number (str | Unset):
        billing_city (str | Unset):
        billing_country_code (str | Unset):
        billing_postal_code (str | Unset):
        billing_street_name (str | Unset):
        billing_subdivision_major (str | Unset):
        billing_subdivision_minor (str | Unset):
        email_address (str | Unset):
        phone_number (str | Unset):
    """

    billing_address_line_1: str | Unset = UNSET
    billing_address_line_2: str | Unset = UNSET
    billing_building_number: str | Unset = UNSET
    billing_city: str | Unset = UNSET
    billing_country_code: str | Unset = UNSET
    billing_postal_code: str | Unset = UNSET
    billing_street_name: str | Unset = UNSET
    billing_subdivision_major: str | Unset = UNSET
    billing_subdivision_minor: str | Unset = UNSET
    email_address: str | Unset = UNSET
    phone_number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_address_line_1 = self.billing_address_line_1

        billing_address_line_2 = self.billing_address_line_2

        billing_building_number = self.billing_building_number

        billing_city = self.billing_city

        billing_country_code = self.billing_country_code

        billing_postal_code = self.billing_postal_code

        billing_street_name = self.billing_street_name

        billing_subdivision_major = self.billing_subdivision_major

        billing_subdivision_minor = self.billing_subdivision_minor

        email_address = self.email_address

        phone_number = self.phone_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_address_line_1 is not UNSET:
            field_dict["billing_address_line_1"] = billing_address_line_1
        if billing_address_line_2 is not UNSET:
            field_dict["billing_address_line_2"] = billing_address_line_2
        if billing_building_number is not UNSET:
            field_dict["billing_building_number"] = billing_building_number
        if billing_city is not UNSET:
            field_dict["billing_city"] = billing_city
        if billing_country_code is not UNSET:
            field_dict["billing_country_code"] = billing_country_code
        if billing_postal_code is not UNSET:
            field_dict["billing_postal_code"] = billing_postal_code
        if billing_street_name is not UNSET:
            field_dict["billing_street_name"] = billing_street_name
        if billing_subdivision_major is not UNSET:
            field_dict["billing_subdivision_major"] = billing_subdivision_major
        if billing_subdivision_minor is not UNSET:
            field_dict["billing_subdivision_minor"] = billing_subdivision_minor
        if email_address is not UNSET:
            field_dict["email_address"] = email_address
        if phone_number is not UNSET:
            field_dict["phone_number"] = phone_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        billing_address_line_1 = d.pop("billing_address_line_1", UNSET)

        billing_address_line_2 = d.pop("billing_address_line_2", UNSET)

        billing_building_number = d.pop("billing_building_number", UNSET)

        billing_city = d.pop("billing_city", UNSET)

        billing_country_code = d.pop("billing_country_code", UNSET)

        billing_postal_code = d.pop("billing_postal_code", UNSET)

        billing_street_name = d.pop("billing_street_name", UNSET)

        billing_subdivision_major = d.pop("billing_subdivision_major", UNSET)

        billing_subdivision_minor = d.pop("billing_subdivision_minor", UNSET)

        email_address = d.pop("email_address", UNSET)

        phone_number = d.pop("phone_number", UNSET)

        digital_commerce_authentication_program = cls(
            billing_address_line_1=billing_address_line_1,
            billing_address_line_2=billing_address_line_2,
            billing_building_number=billing_building_number,
            billing_city=billing_city,
            billing_country_code=billing_country_code,
            billing_postal_code=billing_postal_code,
            billing_street_name=billing_street_name,
            billing_subdivision_major=billing_subdivision_major,
            billing_subdivision_minor=billing_subdivision_minor,
            email_address=email_address,
            phone_number=phone_number,
        )

        digital_commerce_authentication_program.additional_properties = d
        return digital_commerce_authentication_program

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
