from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Device")


@_attrs_define
class Device:
    """Contains information related to the device being provisioned.

    Attributes:
        device_id (str | Unset): Identity number of the device.
        ip_address (str | Unset): Device's IP address.
        language_code (str | Unset): Language the device is configured to use.
        location (str | Unset): Geographic coordinates of the device.
        name (str | Unset): Name of the device.
        phone_number (str | Unset): Device's telephone number.
        token (str | Unset): Unique identifier of the device object.
        type_ (str | Unset): Type of device being provisioned.
    """

    device_id: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    language_code: str | Unset = UNSET
    location: str | Unset = UNSET
    name: str | Unset = UNSET
    phone_number: str | Unset = UNSET
    token: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_id = self.device_id

        ip_address = self.ip_address

        language_code = self.language_code

        location = self.location

        name = self.name

        phone_number = self.phone_number

        token = self.token

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if language_code is not UNSET:
            field_dict["language_code"] = language_code
        if location is not UNSET:
            field_dict["location"] = location
        if name is not UNSET:
            field_dict["name"] = name
        if phone_number is not UNSET:
            field_dict["phone_number"] = phone_number
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_id = d.pop("device_id", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        language_code = d.pop("language_code", UNSET)

        location = d.pop("location", UNSET)

        name = d.pop("name", UNSET)

        phone_number = d.pop("phone_number", UNSET)

        token = d.pop("token", UNSET)

        type_ = d.pop("type", UNSET)

        device = cls(
            device_id=device_id,
            ip_address=ip_address,
            language_code=language_code,
            location=location,
            name=name,
            phone_number=phone_number,
            token=token,
            type_=type_,
        )

        device.additional_properties = d
        return device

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
