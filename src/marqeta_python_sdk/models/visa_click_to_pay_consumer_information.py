from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VisaClickToPayConsumerInformation")


@_attrs_define
class VisaClickToPayConsumerInformation:
    """Object containing cardholder details for Visa Click to Pay operation.

    Attributes:
        country_code (str | Unset): Country code of the cardholder.
        emails (list[str] | Unset): Email addresses of the cardholder.
        external_consumer_id (str | Unset): Unique identifier of the cardholder.
        first_name (str | Unset): First name of the cardholder.
        last_name (str | Unset): Last name of the cardholder.
        locale (str | Unset): Language and country in which the Visa Click to Pay service communicates with the
            cardholder, in ISO-639-1 format.
        middle_name (str | Unset): Middle name of the cardholder.
        phones (list[str] | Unset): Phone numbers of the cardholder.
        state (str | Unset): State of the cardholder.
    """

    country_code: str | Unset = UNSET
    emails: list[str] | Unset = UNSET
    external_consumer_id: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    locale: str | Unset = UNSET
    middle_name: str | Unset = UNSET
    phones: list[str] | Unset = UNSET
    state: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country_code = self.country_code

        emails: list[str] | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = self.emails

        external_consumer_id = self.external_consumer_id

        first_name = self.first_name

        last_name = self.last_name

        locale = self.locale

        middle_name = self.middle_name

        phones: list[str] | Unset = UNSET
        if not isinstance(self.phones, Unset):
            phones = self.phones

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if country_code is not UNSET:
            field_dict["countryCode"] = country_code
        if emails is not UNSET:
            field_dict["emails"] = emails
        if external_consumer_id is not UNSET:
            field_dict["externalConsumerID"] = external_consumer_id
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if locale is not UNSET:
            field_dict["locale"] = locale
        if middle_name is not UNSET:
            field_dict["middleName"] = middle_name
        if phones is not UNSET:
            field_dict["phones"] = phones
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country_code = d.pop("countryCode", UNSET)

        emails = cast(list[str], d.pop("emails", UNSET))

        external_consumer_id = d.pop("externalConsumerID", UNSET)

        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        locale = d.pop("locale", UNSET)

        middle_name = d.pop("middleName", UNSET)

        phones = cast(list[str], d.pop("phones", UNSET))

        state = d.pop("state", UNSET)

        visa_click_to_pay_consumer_information = cls(
            country_code=country_code,
            emails=emails,
            external_consumer_id=external_consumer_id,
            first_name=first_name,
            last_name=last_name,
            locale=locale,
            middle_name=middle_name,
            phones=phones,
            state=state,
        )

        visa_click_to_pay_consumer_information.additional_properties = d
        return visa_click_to_pay_consumer_information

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
