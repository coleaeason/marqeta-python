from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VisaClickToPayUser")


@_attrs_define
class VisaClickToPayUser:
    """User's email address, mobile phone number without country code, first name, last name, locale, and country.

    Attributes:
        country (str): ISO 3166-1 alpha-3 country code.
        email (str): User's email address.
        first_name (str): User's first name.
        last_name (str): User's last name.
        locale (str): The user-provided language choice.
            The ISO 639-2 language code is a two-letter country code that represents a language.

            The ISO maintains the link:https://id.loc.gov/vocabulary/iso639-2.html[ISO 639-2 language codes,
            window="_blank"].
        phone (str): User's mobile phone number according to ITU-T E.164 (2010) number structure.

            *NOTE:* In the E.164 format, the "+" sign is not included.
        user_token (str): Unique identifier of the cardholder.
    """

    country: str
    email: str
    first_name: str
    last_name: str
    locale: str
    phone: str
    user_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country = self.country

        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        locale = self.locale

        phone = self.phone

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "country": country,
                "email": email,
                "firstName": first_name,
                "lastName": last_name,
                "locale": locale,
                "phone": phone,
                "userToken": user_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country = d.pop("country")

        email = d.pop("email")

        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        locale = d.pop("locale")

        phone = d.pop("phone")

        user_token = d.pop("userToken")

        visa_click_to_pay_user = cls(
            country=country,
            email=email,
            first_name=first_name,
            last_name=last_name,
            locale=locale,
            phone=phone,
            user_token=user_token,
        )

        visa_click_to_pay_user.additional_properties = d
        return visa_click_to_pay_user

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
