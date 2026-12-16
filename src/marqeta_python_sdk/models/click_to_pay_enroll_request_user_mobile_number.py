from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ClickToPayEnrollRequestUserMobileNumber")


@_attrs_define
class ClickToPayEnrollRequestUserMobileNumber:
    """User's mobile phone number and country code.

    Attributes:
        country_code (str): User's mobile phone number country code only.
        phone_number (str): User's mobile phone number without country code.
    """

    country_code: str
    phone_number: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country_code = self.country_code

        phone_number = self.phone_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "country_code": country_code,
                "phone_number": phone_number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country_code = d.pop("country_code")

        phone_number = d.pop("phone_number")

        click_to_pay_enroll_request_user_mobile_number = cls(
            country_code=country_code,
            phone_number=phone_number,
        )

        click_to_pay_enroll_request_user_mobile_number.additional_properties = d
        return click_to_pay_enroll_request_user_mobile_number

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
