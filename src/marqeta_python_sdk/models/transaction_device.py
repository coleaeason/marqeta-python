from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TransactionDevice")


@_attrs_define
class TransactionDevice:
    """Contains information about the device used in the transaction to enhance the risk decisioning process.
    Use this data to improve fraud prevention and dispute resolution.

        Attributes:
            binding_id (str | Unset): Unique identifier of the data component bound to the credential.
            ip_address (str | Unset): IP address of the device.
                The presence of the IP address helps determine if the transaction was initiated from an unusual network, helping
                establish a pattern of safe device usage that further confirms the authenticity of the consumer who initiated
                the transaction.
            location (str | Unset): Geographic coordinates of the device.
                Contains the latitude and longitude of the device used when the cardholder was authenticated during checkout.
                This field helps to determine if the transaction was initiated from an unexpected location.
            phone_number (str | Unset): Telephone number of the device.
                Contains the phone number that was used to authenticate the consumer during checkout, or the consumer's
                preferred phone number.
                The presence of the phone number helps establish the consumer's authenticity when matching the phone number
                provided during checkout to a list of known phone numbers for the consumer.
    """

    binding_id: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    location: str | Unset = UNSET
    phone_number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding_id = self.binding_id

        ip_address = self.ip_address

        location = self.location

        phone_number = self.phone_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if binding_id is not UNSET:
            field_dict["binding_id"] = binding_id
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if location is not UNSET:
            field_dict["location"] = location
        if phone_number is not UNSET:
            field_dict["phone_number"] = phone_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        binding_id = d.pop("binding_id", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        location = d.pop("location", UNSET)

        phone_number = d.pop("phone_number", UNSET)

        transaction_device = cls(
            binding_id=binding_id,
            ip_address=ip_address,
            location=location,
            phone_number=phone_number,
        )

        transaction_device.additional_properties = d
        return transaction_device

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
