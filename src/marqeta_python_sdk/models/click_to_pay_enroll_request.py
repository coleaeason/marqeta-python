from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.click_to_pay_enroll_request_callback_authentication_type import (
    ClickToPayEnrollRequestCallbackAuthenticationType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.click_to_pay_enroll_request_user_details import ClickToPayEnrollRequestUserDetails


T = TypeVar("T", bound="ClickToPayEnrollRequest")


@_attrs_define
class ClickToPayEnrollRequest:
    """
    Attributes:
        card_token (str): Unique identifier of the card resource.
        locale_country (str): The user-provided country code.
            The ISO 3166 country code is a two-letter country code that represents a country.
            For example, the numeric code for the United States is `US`.

            The ISO maintains the link:https://www.iso.org/iso-3166-country-codes.html[ISO-3166 country codes,
            window="_blank"].
        locale_language (str): The user-provided language choice.
            The ISO 639-2 language code is a two-letter country code that represents a language.

            The ISO maintains the link:https://id.loc.gov/vocabulary/iso639-2.html[ISO 639-2 language codes,
            window="_blank"].
        user_details (list[ClickToPayEnrollRequestUserDetails]): User's email address and mobile phone number with
            country code.
        user_token (str): Unique identifier of the cardholder.
        basic_auth_password (str | Unset): Basic auth password to access your callback URL if authentication type is
            basic.
            If authentication type is basic, both username and password are required.
        basic_auth_username (str | Unset): Basic auth username to access your callback URL if authentication type is
            basic.
            If authentication type is basic, both username and password are required.
        callback_authentication_type (ClickToPayEnrollRequestCallbackAuthenticationType | Unset): The type of
            authentication required for the callback URL.

            * `OAUTH_BEARER_TOKEN`: OAuth bearer token for the callback URL.
            * `BASIC_AUTH`: Basic auth username and password for the callback URL.
        callback_secret_for_signature (str | Unset): Randomly chosen string used for implementing HMAC-SHA1.

            HMAC-SHA1 provides an added layer of security by authenticating the message and validating message integrity.
            Using this functionality requires that your callback endpoint verify the message signature.
            For information about implementing this functionality, see <</developer-guides/signature-verification, Signature
            Verification>>.
        callback_url (str | Unset): The URL to which the Click to Pay request status is sent via webhooks.
        oauth_bearer_token (str | Unset): OAuth bearer token to access your callback URL if the
            `callback_authentication_type` is `OAUTH_BEARER_TOKEN`.
    """

    card_token: str
    locale_country: str
    locale_language: str
    user_details: list[ClickToPayEnrollRequestUserDetails]
    user_token: str
    basic_auth_password: str | Unset = UNSET
    basic_auth_username: str | Unset = UNSET
    callback_authentication_type: ClickToPayEnrollRequestCallbackAuthenticationType | Unset = UNSET
    callback_secret_for_signature: str | Unset = UNSET
    callback_url: str | Unset = UNSET
    oauth_bearer_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        locale_country = self.locale_country

        locale_language = self.locale_language

        user_details = []
        for user_details_item_data in self.user_details:
            user_details_item = user_details_item_data.to_dict()
            user_details.append(user_details_item)

        user_token = self.user_token

        basic_auth_password = self.basic_auth_password

        basic_auth_username = self.basic_auth_username

        callback_authentication_type: str | Unset = UNSET
        if not isinstance(self.callback_authentication_type, Unset):
            callback_authentication_type = self.callback_authentication_type.value

        callback_secret_for_signature = self.callback_secret_for_signature

        callback_url = self.callback_url

        oauth_bearer_token = self.oauth_bearer_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
                "locale_country": locale_country,
                "locale_language": locale_language,
                "user_details": user_details,
                "user_token": user_token,
            }
        )
        if basic_auth_password is not UNSET:
            field_dict["basic_auth_password"] = basic_auth_password
        if basic_auth_username is not UNSET:
            field_dict["basic_auth_username"] = basic_auth_username
        if callback_authentication_type is not UNSET:
            field_dict["callback_authentication_type"] = callback_authentication_type
        if callback_secret_for_signature is not UNSET:
            field_dict["callback_secret_for_signature"] = callback_secret_for_signature
        if callback_url is not UNSET:
            field_dict["callback_url"] = callback_url
        if oauth_bearer_token is not UNSET:
            field_dict["oauth_bearer_token"] = oauth_bearer_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.click_to_pay_enroll_request_user_details import ClickToPayEnrollRequestUserDetails

        d = dict(src_dict)
        card_token = d.pop("card_token")

        locale_country = d.pop("locale_country")

        locale_language = d.pop("locale_language")

        user_details = []
        _user_details = d.pop("user_details")
        for user_details_item_data in _user_details:
            user_details_item = ClickToPayEnrollRequestUserDetails.from_dict(user_details_item_data)

            user_details.append(user_details_item)

        user_token = d.pop("user_token")

        basic_auth_password = d.pop("basic_auth_password", UNSET)

        basic_auth_username = d.pop("basic_auth_username", UNSET)

        _callback_authentication_type = d.pop("callback_authentication_type", UNSET)
        callback_authentication_type: ClickToPayEnrollRequestCallbackAuthenticationType | Unset
        if isinstance(_callback_authentication_type, Unset):
            callback_authentication_type = UNSET
        else:
            callback_authentication_type = ClickToPayEnrollRequestCallbackAuthenticationType(
                _callback_authentication_type
            )

        callback_secret_for_signature = d.pop("callback_secret_for_signature", UNSET)

        callback_url = d.pop("callback_url", UNSET)

        oauth_bearer_token = d.pop("oauth_bearer_token", UNSET)

        click_to_pay_enroll_request = cls(
            card_token=card_token,
            locale_country=locale_country,
            locale_language=locale_language,
            user_details=user_details,
            user_token=user_token,
            basic_auth_password=basic_auth_password,
            basic_auth_username=basic_auth_username,
            callback_authentication_type=callback_authentication_type,
            callback_secret_for_signature=callback_secret_for_signature,
            callback_url=callback_url,
            oauth_bearer_token=oauth_bearer_token,
        )

        click_to_pay_enroll_request.additional_properties = d
        return click_to_pay_enroll_request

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
