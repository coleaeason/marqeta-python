from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MerchantResponseModel")


@_attrs_define
class MerchantResponseModel:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        name (str):
        active (bool | Unset):  Default: True.
        address1 (str | Unset):
        address2 (str | Unset):
        city (str | Unset):
        contact (str | Unset):
        contact_email (str | Unset):
        country (str | Unset):
        latitude (float | Unset):
        longitude (float | Unset):
        partial_auth_flag (bool | Unset):  Default: True.
        phone (str | Unset):
        province (str | Unset):
        state (str | Unset):
        token (str | Unset): The unique identifier of the merchant
        zip_ (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    name: str
    active: bool | Unset = True
    address1: str | Unset = UNSET
    address2: str | Unset = UNSET
    city: str | Unset = UNSET
    contact: str | Unset = UNSET
    contact_email: str | Unset = UNSET
    country: str | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    partial_auth_flag: bool | Unset = True
    phone: str | Unset = UNSET
    province: str | Unset = UNSET
    state: str | Unset = UNSET
    token: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        name = self.name

        active = self.active

        address1 = self.address1

        address2 = self.address2

        city = self.city

        contact = self.contact

        contact_email = self.contact_email

        country = self.country

        latitude = self.latitude

        longitude = self.longitude

        partial_auth_flag = self.partial_auth_flag

        phone = self.phone

        province = self.province

        state = self.state

        token = self.token

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "name": name,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if city is not UNSET:
            field_dict["city"] = city
        if contact is not UNSET:
            field_dict["contact"] = contact
        if contact_email is not UNSET:
            field_dict["contact_email"] = contact_email
        if country is not UNSET:
            field_dict["country"] = country
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if partial_auth_flag is not UNSET:
            field_dict["partial_auth_flag"] = partial_auth_flag
        if phone is not UNSET:
            field_dict["phone"] = phone
        if province is not UNSET:
            field_dict["province"] = province
        if state is not UNSET:
            field_dict["state"] = state
        if token is not UNSET:
            field_dict["token"] = token
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        name = d.pop("name")

        active = d.pop("active", UNSET)

        address1 = d.pop("address1", UNSET)

        address2 = d.pop("address2", UNSET)

        city = d.pop("city", UNSET)

        contact = d.pop("contact", UNSET)

        contact_email = d.pop("contact_email", UNSET)

        country = d.pop("country", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        partial_auth_flag = d.pop("partial_auth_flag", UNSET)

        phone = d.pop("phone", UNSET)

        province = d.pop("province", UNSET)

        state = d.pop("state", UNSET)

        token = d.pop("token", UNSET)

        zip_ = d.pop("zip", UNSET)

        merchant_response_model = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            name=name,
            active=active,
            address1=address1,
            address2=address2,
            city=city,
            contact=contact,
            contact_email=contact_email,
            country=country,
            latitude=latitude,
            longitude=longitude,
            partial_auth_flag=partial_auth_flag,
            phone=phone,
            province=province,
            state=state,
            token=token,
            zip_=zip_,
        )

        merchant_response_model.additional_properties = d
        return merchant_response_model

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
