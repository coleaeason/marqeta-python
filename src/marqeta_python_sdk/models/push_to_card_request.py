from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PushToCardRequest")


@_attrs_define
class PushToCardRequest:
    """
    Attributes:
        address_1 (str):
        city (str):
        country (str):
        cvv (str):
        exp_date (str):
        name_on_card (str):
        pan (str):
        postal_code (str):
        state (str):
        token (str):
        user_token (str):
        address_2 (str | Unset):
    """

    address_1: str
    city: str
    country: str
    cvv: str
    exp_date: str
    name_on_card: str
    pan: str
    postal_code: str
    state: str
    token: str
    user_token: str
    address_2: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address_1 = self.address_1

        city = self.city

        country = self.country

        cvv = self.cvv

        exp_date = self.exp_date

        name_on_card = self.name_on_card

        pan = self.pan

        postal_code = self.postal_code

        state = self.state

        token = self.token

        user_token = self.user_token

        address_2 = self.address_2

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address_1": address_1,
                "city": city,
                "country": country,
                "cvv": cvv,
                "exp_date": exp_date,
                "name_on_card": name_on_card,
                "pan": pan,
                "postal_code": postal_code,
                "state": state,
                "token": token,
                "user_token": user_token,
            }
        )
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address_1 = d.pop("address_1")

        city = d.pop("city")

        country = d.pop("country")

        cvv = d.pop("cvv")

        exp_date = d.pop("exp_date")

        name_on_card = d.pop("name_on_card")

        pan = d.pop("pan")

        postal_code = d.pop("postal_code")

        state = d.pop("state")

        token = d.pop("token")

        user_token = d.pop("user_token")

        address_2 = d.pop("address_2", UNSET)

        push_to_card_request = cls(
            address_1=address_1,
            city=city,
            country=country,
            cvv=cvv,
            exp_date=exp_date,
            name_on_card=name_on_card,
            pan=pan,
            postal_code=postal_code,
            state=state,
            token=token,
            user_token=user_token,
            address_2=address_2,
        )

        push_to_card_request.additional_properties = d
        return push_to_card_request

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
