from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PrimaryContactInfoModel")


@_attrs_define
class PrimaryContactInfoModel:
    """
    Attributes:
        department (str | Unset):
        email (str | Unset):
        extension (str | Unset):
        fax (str | Unset):
        full_name (str | Unset):
        mobile (str | Unset):
        phone (str | Unset):
        title (str | Unset):
    """

    department: str | Unset = UNSET
    email: str | Unset = UNSET
    extension: str | Unset = UNSET
    fax: str | Unset = UNSET
    full_name: str | Unset = UNSET
    mobile: str | Unset = UNSET
    phone: str | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        department = self.department

        email = self.email

        extension = self.extension

        fax = self.fax

        full_name = self.full_name

        mobile = self.mobile

        phone = self.phone

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if department is not UNSET:
            field_dict["department"] = department
        if email is not UNSET:
            field_dict["email"] = email
        if extension is not UNSET:
            field_dict["extension"] = extension
        if fax is not UNSET:
            field_dict["fax"] = fax
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if mobile is not UNSET:
            field_dict["mobile"] = mobile
        if phone is not UNSET:
            field_dict["phone"] = phone
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        department = d.pop("department", UNSET)

        email = d.pop("email", UNSET)

        extension = d.pop("extension", UNSET)

        fax = d.pop("fax", UNSET)

        full_name = d.pop("full_name", UNSET)

        mobile = d.pop("mobile", UNSET)

        phone = d.pop("phone", UNSET)

        title = d.pop("title", UNSET)

        primary_contact_info_model = cls(
            department=department,
            email=email,
            extension=extension,
            fax=fax,
            full_name=full_name,
            mobile=mobile,
            phone=phone,
            title=title,
        )

        primary_contact_info_model.additional_properties = d
        return primary_contact_info_model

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
