from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PushToCardResponse")


@_attrs_define
class PushToCardResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        address_1 (str | Unset):
        address_2 (str | Unset):
        city (str | Unset):
        country (str | Unset):
        exp_date (str | Unset):
        fast_fund_transfer_eligible (bool | Unset):  Default: False.
        gambling_fund_transfer_eligible (bool | Unset):  Default: False.
        last_four (str | Unset):
        last_name (str | Unset):
        name_on_card (str | Unset):
        postal_code (str | Unset):
        state (str | Unset):
        token (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    address_1: str | Unset = UNSET
    address_2: str | Unset = UNSET
    city: str | Unset = UNSET
    country: str | Unset = UNSET
    exp_date: str | Unset = UNSET
    fast_fund_transfer_eligible: bool | Unset = False
    gambling_fund_transfer_eligible: bool | Unset = False
    last_four: str | Unset = UNSET
    last_name: str | Unset = UNSET
    name_on_card: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    state: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        address_1 = self.address_1

        address_2 = self.address_2

        city = self.city

        country = self.country

        exp_date = self.exp_date

        fast_fund_transfer_eligible = self.fast_fund_transfer_eligible

        gambling_fund_transfer_eligible = self.gambling_fund_transfer_eligible

        last_four = self.last_four

        last_name = self.last_name

        name_on_card = self.name_on_card

        postal_code = self.postal_code

        state = self.state

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
            }
        )
        if address_1 is not UNSET:
            field_dict["address_1"] = address_1
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if exp_date is not UNSET:
            field_dict["exp_date"] = exp_date
        if fast_fund_transfer_eligible is not UNSET:
            field_dict["fast_fund_transfer_eligible"] = fast_fund_transfer_eligible
        if gambling_fund_transfer_eligible is not UNSET:
            field_dict["gambling_fund_transfer_eligible"] = gambling_fund_transfer_eligible
        if last_four is not UNSET:
            field_dict["last_four"] = last_four
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if name_on_card is not UNSET:
            field_dict["name_on_card"] = name_on_card
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if state is not UNSET:
            field_dict["state"] = state
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        address_1 = d.pop("address_1", UNSET)

        address_2 = d.pop("address_2", UNSET)

        city = d.pop("city", UNSET)

        country = d.pop("country", UNSET)

        exp_date = d.pop("exp_date", UNSET)

        fast_fund_transfer_eligible = d.pop("fast_fund_transfer_eligible", UNSET)

        gambling_fund_transfer_eligible = d.pop("gambling_fund_transfer_eligible", UNSET)

        last_four = d.pop("last_four", UNSET)

        last_name = d.pop("last_name", UNSET)

        name_on_card = d.pop("name_on_card", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        state = d.pop("state", UNSET)

        token = d.pop("token", UNSET)

        push_to_card_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            address_1=address_1,
            address_2=address_2,
            city=city,
            country=country,
            exp_date=exp_date,
            fast_fund_transfer_eligible=fast_fund_transfer_eligible,
            gambling_fund_transfer_eligible=gambling_fund_transfer_eligible,
            last_four=last_four,
            last_name=last_name,
            name_on_card=name_on_card,
            postal_code=postal_code,
            state=state,
            token=token,
        )

        push_to_card_response.additional_properties = d
        return push_to_card_response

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
