from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserValidationRequest")


@_attrs_define
class UserValidationRequest:
    """
    Attributes:
        birth_date (datetime.datetime | Unset): yyyy-MM-dd
        phone (str | Unset): Phone #
        random_name_line1_postfix (str | Unset): Six-char random name postfix
        ssn (str | Unset): Last four digits of SSN
    """

    birth_date: datetime.datetime | Unset = UNSET
    phone: str | Unset = UNSET
    random_name_line1_postfix: str | Unset = UNSET
    ssn: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        birth_date: str | Unset = UNSET
        if not isinstance(self.birth_date, Unset):
            birth_date = self.birth_date.isoformat()

        phone = self.phone

        random_name_line1_postfix = self.random_name_line1_postfix

        ssn = self.ssn

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if birth_date is not UNSET:
            field_dict["birth_date"] = birth_date
        if phone is not UNSET:
            field_dict["phone"] = phone
        if random_name_line1_postfix is not UNSET:
            field_dict["random_name_line1_postfix"] = random_name_line1_postfix
        if ssn is not UNSET:
            field_dict["ssn"] = ssn

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _birth_date = d.pop("birth_date", UNSET)
        birth_date: datetime.datetime | Unset
        if isinstance(_birth_date, Unset):
            birth_date = UNSET
        else:
            birth_date = datetime.datetime.fromisoformat(_birth_date)

        phone = d.pop("phone", UNSET)

        random_name_line1_postfix = d.pop("random_name_line1_postfix", UNSET)

        ssn = d.pop("ssn", UNSET)

        user_validation_request = cls(
            birth_date=birth_date,
            phone=phone,
            random_name_line1_postfix=random_name_line1_postfix,
            ssn=ssn,
        )

        user_validation_request.additional_properties = d
        return user_validation_request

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
