from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CardHolderAddressUpdateModel")


@_attrs_define
class CardHolderAddressUpdateModel:
    """
    Attributes:
        active (bool | Unset):  Default: True.
        address_1 (str | Unset):
        address_2 (str | Unset):
        city (str | Unset):
        country (str | Unset):
        first_name (str | Unset):
        is_default_address (bool | Unset):  Default: False.
        last_name (str | Unset):
        phone (str | Unset):
        postal_code (str | Unset):
        state (str | Unset):
        zip_ (str | Unset):
    """

    active: bool | Unset = True
    address_1: str | Unset = UNSET
    address_2: str | Unset = UNSET
    city: str | Unset = UNSET
    country: str | Unset = UNSET
    first_name: str | Unset = UNSET
    is_default_address: bool | Unset = False
    last_name: str | Unset = UNSET
    phone: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    state: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        address_1 = self.address_1

        address_2 = self.address_2

        city = self.city

        country = self.country

        first_name = self.first_name

        is_default_address = self.is_default_address

        last_name = self.last_name

        phone = self.phone

        postal_code = self.postal_code

        state = self.state

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if address_1 is not UNSET:
            field_dict["address_1"] = address_1
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if is_default_address is not UNSET:
            field_dict["is_default_address"] = is_default_address
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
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
        active = d.pop("active", UNSET)

        address_1 = d.pop("address_1", UNSET)

        address_2 = d.pop("address_2", UNSET)

        city = d.pop("city", UNSET)

        country = d.pop("country", UNSET)

        first_name = d.pop("first_name", UNSET)

        is_default_address = d.pop("is_default_address", UNSET)

        last_name = d.pop("last_name", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        state = d.pop("state", UNSET)

        zip_ = d.pop("zip", UNSET)

        card_holder_address_update_model = cls(
            active=active,
            address_1=address_1,
            address_2=address_2,
            city=city,
            country=country,
            first_name=first_name,
            is_default_address=is_default_address,
            last_name=last_name,
            phone=phone,
            postal_code=postal_code,
            state=state,
            zip_=zip_,
        )

        card_holder_address_update_model.additional_properties = d
        return card_holder_address_update_model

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
