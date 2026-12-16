from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AndroidPushTokenRequestAddress")


@_attrs_define
class AndroidPushTokenRequestAddress:
    """Specifies the cardholder address.

    Attributes:
        address1 (str | Unset): Street address of the cardholder.
        address2 (str | Unset): Additional address information for the cardholder, such as a suite or apartment number.

            `Suite 600`, for example.
        city (str | Unset): City of the cardholder.
        country (str | Unset): Two-character link:https://www.iso.org/iso-3166-country-codes.html[ISO alpha-2 country
            code, window="_blank"].
            `US`, for example.
        name (str | Unset): Name of the cardholder.
        phone (str | Unset): Telephone number of the cardholder.
        postal_code (str | Unset): Postal code of the cardholder, such as a United States ZIP code.
            `94612`, for example.
        state (str | Unset): Two-character state, provincial, or territorial abbreviation.

            For the complete list, see <</core-api/kyc-
            verification#_valid_state_provincial_territorial_and_federal_abbreviations, Valid state, provincial,
            territorial, and federal abbreviations>>.
        zip_ (str | Unset):
    """

    address1: str | Unset = UNSET
    address2: str | Unset = UNSET
    city: str | Unset = UNSET
    country: str | Unset = UNSET
    name: str | Unset = UNSET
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

        name = self.name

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
        if name is not UNSET:
            field_dict["name"] = name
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

        name = d.pop("name", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        state = d.pop("state", UNSET)

        zip_ = d.pop("zip", UNSET)

        android_push_token_request_address = cls(
            address1=address1,
            address2=address2,
            city=city,
            country=country,
            name=name,
            phone=phone,
            postal_code=postal_code,
            state=state,
            zip_=zip_,
        )

        android_push_token_request_address.additional_properties = d
        return android_push_token_request_address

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
