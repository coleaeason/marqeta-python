from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdsBillingAddress")


@_attrs_define
class AdsBillingAddress:
    """Billing address for the payment credential.

    Attributes:
        country (str): Country of the billing address associated with the payment credential, expressed as an ISO 3166
            code.
            For example, the numeric code for the United States is `840` and the alpha-3 code is `USA`.

            The ISO maintains the link:https://www.iso.org/iso-3166-country-codes.html[full list of ISO 3166 country codes,
            window="_blank"].
        address_line_1 (str | Unset): Address line 1 of the billing address associated with the payment credential.
        address_line_2 (str | Unset): Address line 2 of the billing address associated with the payment credential.
        building_number (str | Unset): Building number of the billing address associated with the payment credential.
        city (str | Unset): City of the billing address associated with the payment credential.
        minor_subdivision (str | Unset): Minor subdivision of the billing address associated with the payment
            credential.
        postal_code (str | Unset): Postal code of the billing address associated with the payment credential.
        state (str | Unset): State of the billing address associated with the payment credential.
        street_name (str | Unset): Street name of the billing address associated with the payment credential.
    """

    country: str
    address_line_1: str | Unset = UNSET
    address_line_2: str | Unset = UNSET
    building_number: str | Unset = UNSET
    city: str | Unset = UNSET
    minor_subdivision: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    state: str | Unset = UNSET
    street_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country = self.country

        address_line_1 = self.address_line_1

        address_line_2 = self.address_line_2

        building_number = self.building_number

        city = self.city

        minor_subdivision = self.minor_subdivision

        postal_code = self.postal_code

        state = self.state

        street_name = self.street_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "country": country,
            }
        )
        if address_line_1 is not UNSET:
            field_dict["addressLine1"] = address_line_1
        if address_line_2 is not UNSET:
            field_dict["addressLine2"] = address_line_2
        if building_number is not UNSET:
            field_dict["buildingNumber"] = building_number
        if city is not UNSET:
            field_dict["city"] = city
        if minor_subdivision is not UNSET:
            field_dict["minorSubdivision"] = minor_subdivision
        if postal_code is not UNSET:
            field_dict["postalCode"] = postal_code
        if state is not UNSET:
            field_dict["state"] = state
        if street_name is not UNSET:
            field_dict["streetName"] = street_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country = d.pop("country")

        address_line_1 = d.pop("addressLine1", UNSET)

        address_line_2 = d.pop("addressLine2", UNSET)

        building_number = d.pop("buildingNumber", UNSET)

        city = d.pop("city", UNSET)

        minor_subdivision = d.pop("minorSubdivision", UNSET)

        postal_code = d.pop("postalCode", UNSET)

        state = d.pop("state", UNSET)

        street_name = d.pop("streetName", UNSET)

        ads_billing_address = cls(
            country=country,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            building_number=building_number,
            city=city,
            minor_subdivision=minor_subdivision,
            postal_code=postal_code,
            state=state,
            street_name=street_name,
        )

        ads_billing_address.additional_properties = d
        return ads_billing_address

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
