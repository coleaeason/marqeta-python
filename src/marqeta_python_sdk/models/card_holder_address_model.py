from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CardHolderAddressModel")


@_attrs_define
class CardHolderAddressModel:
    """
    Attributes:
        address_1 (str):
        city (str):
        country (str):
        first_name (str):
        last_name (str):
        state (str):
        active (bool | Unset):  Default: True.
        address_2 (str | Unset):
        business_token (str | Unset): Required if 'user_token' is not specified
        is_default_address (bool | Unset):  Default: False.
        phone (str | Unset):
        postal_code (str | Unset): Required if 'zip' is not specified
        token (str | Unset):
        user_token (str | Unset): Required if 'business_token' is not specified
        zip_ (str | Unset): Required if 'postal_code' is not specified
    """

    address_1: str
    city: str
    country: str
    first_name: str
    last_name: str
    state: str
    active: bool | Unset = True
    address_2: str | Unset = UNSET
    business_token: str | Unset = UNSET
    is_default_address: bool | Unset = False
    phone: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address_1 = self.address_1

        city = self.city

        country = self.country

        first_name = self.first_name

        last_name = self.last_name

        state = self.state

        active = self.active

        address_2 = self.address_2

        business_token = self.business_token

        is_default_address = self.is_default_address

        phone = self.phone

        postal_code = self.postal_code

        token = self.token

        user_token = self.user_token

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address_1": address_1,
                "city": city,
                "country": country,
                "first_name": first_name,
                "last_name": last_name,
                "state": state,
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
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address_1 = d.pop("address_1")

        city = d.pop("city")

        country = d.pop("country")

        first_name = d.pop("first_name")

        last_name = d.pop("last_name")

        state = d.pop("state")

        active = d.pop("active", UNSET)

        address_2 = d.pop("address_2", UNSET)

        business_token = d.pop("business_token", UNSET)

        is_default_address = d.pop("is_default_address", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        zip_ = d.pop("zip", UNSET)

        card_holder_address_model = cls(
            address_1=address_1,
            city=city,
            country=country,
            first_name=first_name,
            last_name=last_name,
            state=state,
            active=active,
            address_2=address_2,
            business_token=business_token,
            is_default_address=is_default_address,
            phone=phone,
            postal_code=postal_code,
            token=token,
            user_token=user_token,
            zip_=zip_,
        )

        card_holder_address_model.additional_properties = d
        return card_holder_address_model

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
