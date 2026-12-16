from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StoreResponseModel")


@_attrs_define
class StoreResponseModel:
    """
    Attributes:
        address1 (str):
        city (str):
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        merchant_token (str):
        mid (str):
        name (str):
        state (str):
        active (bool | Unset):  Default: True.
        address2 (str | Unset):
        contact (str | Unset):
        contact_email (str | Unset):
        country (str | Unset):
        keyed_auth_cvv_enforced (bool | Unset):  Default: False.
        latitude (float | Unset):
        longitude (float | Unset):
        network_mid (str | Unset):
        partial_approval_capable (bool | Unset):  Default: False.
        partial_auth_flag (bool | Unset): 1 char max Default: True.
        phone (str | Unset):
        postal_code (str | Unset):
        province (str | Unset):
        token (str | Unset): The unique identifier of the merchant
        zip_ (str | Unset):
    """

    address1: str
    city: str
    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    merchant_token: str
    mid: str
    name: str
    state: str
    active: bool | Unset = True
    address2: str | Unset = UNSET
    contact: str | Unset = UNSET
    contact_email: str | Unset = UNSET
    country: str | Unset = UNSET
    keyed_auth_cvv_enforced: bool | Unset = False
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    network_mid: str | Unset = UNSET
    partial_approval_capable: bool | Unset = False
    partial_auth_flag: bool | Unset = True
    phone: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    province: str | Unset = UNSET
    token: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address1 = self.address1

        city = self.city

        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        merchant_token = self.merchant_token

        mid = self.mid

        name = self.name

        state = self.state

        active = self.active

        address2 = self.address2

        contact = self.contact

        contact_email = self.contact_email

        country = self.country

        keyed_auth_cvv_enforced = self.keyed_auth_cvv_enforced

        latitude = self.latitude

        longitude = self.longitude

        network_mid = self.network_mid

        partial_approval_capable = self.partial_approval_capable

        partial_auth_flag = self.partial_auth_flag

        phone = self.phone

        postal_code = self.postal_code

        province = self.province

        token = self.token

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address1": address1,
                "city": city,
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "merchant_token": merchant_token,
                "mid": mid,
                "name": name,
                "state": state,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if contact is not UNSET:
            field_dict["contact"] = contact
        if contact_email is not UNSET:
            field_dict["contact_email"] = contact_email
        if country is not UNSET:
            field_dict["country"] = country
        if keyed_auth_cvv_enforced is not UNSET:
            field_dict["keyed_auth_cvv_enforced"] = keyed_auth_cvv_enforced
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if network_mid is not UNSET:
            field_dict["network_mid"] = network_mid
        if partial_approval_capable is not UNSET:
            field_dict["partial_approval_capable"] = partial_approval_capable
        if partial_auth_flag is not UNSET:
            field_dict["partial_auth_flag"] = partial_auth_flag
        if phone is not UNSET:
            field_dict["phone"] = phone
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if province is not UNSET:
            field_dict["province"] = province
        if token is not UNSET:
            field_dict["token"] = token
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address1 = d.pop("address1")

        city = d.pop("city")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        merchant_token = d.pop("merchant_token")

        mid = d.pop("mid")

        name = d.pop("name")

        state = d.pop("state")

        active = d.pop("active", UNSET)

        address2 = d.pop("address2", UNSET)

        contact = d.pop("contact", UNSET)

        contact_email = d.pop("contact_email", UNSET)

        country = d.pop("country", UNSET)

        keyed_auth_cvv_enforced = d.pop("keyed_auth_cvv_enforced", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        network_mid = d.pop("network_mid", UNSET)

        partial_approval_capable = d.pop("partial_approval_capable", UNSET)

        partial_auth_flag = d.pop("partial_auth_flag", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        province = d.pop("province", UNSET)

        token = d.pop("token", UNSET)

        zip_ = d.pop("zip", UNSET)

        store_response_model = cls(
            address1=address1,
            city=city,
            created_time=created_time,
            last_modified_time=last_modified_time,
            merchant_token=merchant_token,
            mid=mid,
            name=name,
            state=state,
            active=active,
            address2=address2,
            contact=contact,
            contact_email=contact_email,
            country=country,
            keyed_auth_cvv_enforced=keyed_auth_cvv_enforced,
            latitude=latitude,
            longitude=longitude,
            network_mid=network_mid,
            partial_approval_capable=partial_approval_capable,
            partial_auth_flag=partial_auth_flag,
            phone=phone,
            postal_code=postal_code,
            province=province,
            token=token,
            zip_=zip_,
        )

        store_response_model.additional_properties = d
        return store_response_model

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
