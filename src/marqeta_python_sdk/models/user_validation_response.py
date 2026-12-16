from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UserValidationResponse")


@_attrs_define
class UserValidationResponse:
    """
    Attributes:
        birth_date (bool): yyyy-MM-dd Default: False.
        phone (bool): 10 char max, phone number Default: False.
        random_name_line1_postfix (bool): Six-char random name postfix Default: False.
        ssn (bool): Last four digits of SSN Default: False.
    """

    birth_date: bool = False
    phone: bool = False
    random_name_line1_postfix: bool = False
    ssn: bool = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        birth_date = self.birth_date

        phone = self.phone

        random_name_line1_postfix = self.random_name_line1_postfix

        ssn = self.ssn

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "birth_date": birth_date,
                "phone": phone,
                "random_name_line1_postfix": random_name_line1_postfix,
                "ssn": ssn,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        birth_date = d.pop("birth_date")

        phone = d.pop("phone")

        random_name_line1_postfix = d.pop("random_name_line1_postfix")

        ssn = d.pop("ssn")

        user_validation_response = cls(
            birth_date=birth_date,
            phone=phone,
            random_name_line1_postfix=random_name_line1_postfix,
            ssn=ssn,
        )

        user_validation_response.additional_properties = d
        return user_validation_response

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
