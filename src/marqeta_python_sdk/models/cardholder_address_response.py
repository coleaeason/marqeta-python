from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CardholderAddressResponse")


@_attrs_define
class CardholderAddressResponse:
    """Contains information about the billing address of the funding source.

    Attributes:
        address_1 (str): Street address of the funding source.
        city (str): City of the funding source.
        country (str): Country of the funding source.
        created_time (datetime.datetime): Date and time when the address was created, in UTC.
        first_name (str): First name of the account holder associated with the funding source.
        last_modified_time (datetime.datetime): Date and time when the address was last modified, in UTC.

            This field is returned if it exists in the resource.
        last_name (str): Last name of the account holder associated with the funding source.
        postal_code (str): Postal code of the funding source.
        state (str): Two-character state, provincial, or territorial abbreviation.

            For the complete list, see <</core-api/kyc-
            verification#_valid_state_provincial_territorial_and_federal_abbreviations, Valid state, provincial,
            territorial, and federal abbreviations>>.
        token (str): Unique identifier of the `funding_source_address` object.
        zip_ (str): United States ZIP code of the funding source.
        active (bool | Unset): Whether the address is active. Default: False.
        address_2 (str | Unset): Additional address information for the funding source.

            This field is returned if it exists in the resource.
        business_token (str | Unset): Unique identifier of the business account holder associated with the address.

            This field is returned if it exists in the resource.
        is_default_address (bool | Unset): Whether this address is the default address used by the funding source.
            Default: False.
        phone (str | Unset): Phone number of the funding source.

            This field is returned if it exists in the resource.
        user_token (str | Unset): Unique identifier of the user account holder associated with the address.

            This field is returned if it exists in the resource.
    """

    address_1: str
    city: str
    country: str
    created_time: datetime.datetime
    first_name: str
    last_modified_time: datetime.datetime
    last_name: str
    postal_code: str
    state: str
    token: str
    zip_: str
    active: bool | Unset = False
    address_2: str | Unset = UNSET
    business_token: str | Unset = UNSET
    is_default_address: bool | Unset = False
    phone: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address_1 = self.address_1

        city = self.city

        country = self.country

        created_time = self.created_time.isoformat()

        first_name = self.first_name

        last_modified_time = self.last_modified_time.isoformat()

        last_name = self.last_name

        postal_code = self.postal_code

        state = self.state

        token = self.token

        zip_ = self.zip_

        active = self.active

        address_2 = self.address_2

        business_token = self.business_token

        is_default_address = self.is_default_address

        phone = self.phone

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address_1": address_1,
                "city": city,
                "country": country,
                "created_time": created_time,
                "first_name": first_name,
                "last_modified_time": last_modified_time,
                "last_name": last_name,
                "postal_code": postal_code,
                "state": state,
                "token": token,
                "zip": zip_,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if is_default_address is not UNSET:
            field_dict["is_default_address"] = is_default_address
        if phone is not UNSET:
            field_dict["phone"] = phone
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address_1 = d.pop("address_1")

        city = d.pop("city")

        country = d.pop("country")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        first_name = d.pop("first_name")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        last_name = d.pop("last_name")

        postal_code = d.pop("postal_code")

        state = d.pop("state")

        token = d.pop("token")

        zip_ = d.pop("zip")

        active = d.pop("active", UNSET)

        address_2 = d.pop("address_2", UNSET)

        business_token = d.pop("business_token", UNSET)

        is_default_address = d.pop("is_default_address", UNSET)

        phone = d.pop("phone", UNSET)

        user_token = d.pop("user_token", UNSET)

        cardholder_address_response = cls(
            address_1=address_1,
            city=city,
            country=country,
            created_time=created_time,
            first_name=first_name,
            last_modified_time=last_modified_time,
            last_name=last_name,
            postal_code=postal_code,
            state=state,
            token=token,
            zip_=zip_,
            active=active,
            address_2=address_2,
            business_token=business_token,
            is_default_address=is_default_address,
            phone=phone,
            user_token=user_token,
        )

        cardholder_address_response.additional_properties = d
        return cardholder_address_response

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
