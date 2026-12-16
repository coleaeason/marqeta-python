from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentFacilitatorModel")


@_attrs_define
class PaymentFacilitatorModel:
    """Information about the payment facilitator of an account funding or original credit transaction.

    Attributes:
        city (str | Unset): Payment facilitator's city.
        country_code (str | Unset): Payment facilitator's country code.
        postal_code (str | Unset): Payment facilitator's postal code.
        state (str | Unset): Payment facilitator's state location.
        street_address (str | Unset): Payment facilitator's street address.
    """

    city: str | Unset = UNSET
    country_code: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    state: str | Unset = UNSET
    street_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        city = self.city

        country_code = self.country_code

        postal_code = self.postal_code

        state = self.state

        street_address = self.street_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if city is not UNSET:
            field_dict["city"] = city
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if state is not UNSET:
            field_dict["state"] = state
        if street_address is not UNSET:
            field_dict["street_address"] = street_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        city = d.pop("city", UNSET)

        country_code = d.pop("country_code", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        state = d.pop("state", UNSET)

        street_address = d.pop("street_address", UNSET)

        payment_facilitator_model = cls(
            city=city,
            country_code=country_code,
            postal_code=postal_code,
            state=state,
            street_address=street_address,
        )

        payment_facilitator_model.additional_properties = d
        return payment_facilitator_model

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
