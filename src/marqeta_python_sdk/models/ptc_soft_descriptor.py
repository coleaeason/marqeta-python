from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ptc_address import PTCAddress
    from ..models.ptc_phone import PTCPhone


T = TypeVar("T", bound="PTCSoftDescriptor")


@_attrs_define
class PTCSoftDescriptor:
    """
    Attributes:
        address (PTCAddress):
        name (str):
        email (str | Unset):
        phone (PTCPhone | Unset):
    """

    address: PTCAddress
    name: str
    email: str | Unset = UNSET
    phone: PTCPhone | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address.to_dict()

        name = self.name

        email = self.email

        phone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.phone, Unset):
            phone = self.phone.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "name": name,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ptc_address import PTCAddress
        from ..models.ptc_phone import PTCPhone

        d = dict(src_dict)
        address = PTCAddress.from_dict(d.pop("address"))

        name = d.pop("name")

        email = d.pop("email", UNSET)

        _phone = d.pop("phone", UNSET)
        phone: PTCPhone | Unset
        if isinstance(_phone, Unset):
            phone = UNSET
        else:
            phone = PTCPhone.from_dict(_phone)

        ptc_soft_descriptor = cls(
            address=address,
            name=name,
            email=email,
            phone=phone,
        )

        ptc_soft_descriptor.additional_properties = d
        return ptc_soft_descriptor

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
