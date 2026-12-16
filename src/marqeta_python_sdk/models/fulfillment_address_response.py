from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FulfillmentAddressResponse")


@_attrs_define
class FulfillmentAddressResponse:
    """Specifies a fulfillment shipping or return address.

    Attributes:
        address1 (str | Unset): Number and street of the address.

            This field is returned if it exists in the resource.
        address2 (str | Unset): Additional address information.

            This field is returned if it exists in the resource.
        city (str | Unset): City of the address.

            This field is returned if it exists in the resource.
        country (str | Unset): Country of the address.

            This field is returned if it exists in the resource.
        first_name (str | Unset): First name of the addressee.

            This field is returned if it exists in the resource.
        last_name (str | Unset): Last name of the addressee.

            This field is returned if it exists in the resource.
        middle_name (str | Unset): Middle name of the addressee.

            This field is returned if it exists in the resource.
        phone (str | Unset): Telephone number of the addressee.

            This field is returned if it exists in the resource.
        postal_code (str | Unset): Postal code of the address.

            This field is returned if it exists in the resource.
        state (str | Unset): State or province of the address.

            This field is returned if it exists in the resource.
        zip_ (str | Unset): United States ZIP code of the address.

            This field is returned if it exists in the resource.
    """

    address1: str | Unset = UNSET
    address2: str | Unset = UNSET
    city: str | Unset = UNSET
    country: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    middle_name: str | Unset = UNSET
    phone: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    state: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address1 = self.address1

        address2 = self.address2

        city = self.city

        country = self.country

        first_name = self.first_name

        last_name = self.last_name

        middle_name = self.middle_name

        phone = self.phone

        postal_code = self.postal_code

        state = self.state

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if middle_name is not UNSET:
            field_dict["middle_name"] = middle_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if state is not UNSET:
            field_dict["state"] = state
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address1 = d.pop("address1", UNSET)

        address2 = d.pop("address2", UNSET)

        city = d.pop("city", UNSET)

        country = d.pop("country", UNSET)

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        middle_name = d.pop("middle_name", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        state = d.pop("state", UNSET)

        zip_ = d.pop("zip", UNSET)

        fulfillment_address_response = cls(
            address1=address1,
            address2=address2,
            city=city,
            country=country,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            phone=phone,
            postal_code=postal_code,
            state=state,
            zip_=zip_,
        )

        fulfillment_address_response.additional_properties = d
        return fulfillment_address_response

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
