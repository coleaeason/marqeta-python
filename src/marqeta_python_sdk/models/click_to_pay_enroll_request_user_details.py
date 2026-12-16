from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.click_to_pay_enroll_request_user_mobile_number import ClickToPayEnrollRequestUserMobileNumber


T = TypeVar("T", bound="ClickToPayEnrollRequestUserDetails")


@_attrs_define
class ClickToPayEnrollRequestUserDetails:
    """User's email address and mobile phone number with country code.

    Attributes:
        email_address (str): User's email address.
        mobile_number (ClickToPayEnrollRequestUserMobileNumber): User's mobile phone number and country code.
    """

    email_address: str
    mobile_number: ClickToPayEnrollRequestUserMobileNumber
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email_address = self.email_address

        mobile_number = self.mobile_number.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email_address": email_address,
                "mobile_number": mobile_number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.click_to_pay_enroll_request_user_mobile_number import ClickToPayEnrollRequestUserMobileNumber

        d = dict(src_dict)
        email_address = d.pop("email_address")

        mobile_number = ClickToPayEnrollRequestUserMobileNumber.from_dict(d.pop("mobile_number"))

        click_to_pay_enroll_request_user_details = cls(
            email_address=email_address,
            mobile_number=mobile_number,
        )

        click_to_pay_enroll_request_user_details.additional_properties = d
        return click_to_pay_enroll_request_user_details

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
