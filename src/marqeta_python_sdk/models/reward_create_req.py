from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="RewardCreateReq")


@_attrs_define
class RewardCreateReq:
    """
    Attributes:
        amount (float): Amount of the reward.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        description (str): Description of the reward.
        forced (bool | Unset): Allows you to force the creation of a reward on an account.

            By default, reward creation is not permitted for accounts with a status of `SUSPENDED` or `TERMINATED` if more
            than 90 days have passed since the status transition.
        note (str | Unset): Additional information about the reward.
        token (str | Unset): Unique identifier of the reward.
    """

    amount: float
    currency_code: CurrencyCode
    description: str
    forced: bool | Unset = UNSET
    note: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code.value

        description = self.description

        forced = self.forced

        note = self.note

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "description": description,
            }
        )
        if forced is not UNSET:
            field_dict["forced"] = forced
        if note is not UNSET:
            field_dict["note"] = note
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        forced = d.pop("forced", UNSET)

        note = d.pop("note", UNSET)

        token = d.pop("token", UNSET)

        reward_create_req = cls(
            amount=amount,
            currency_code=currency_code,
            description=description,
            forced=forced,
            note=note,
            token=token,
        )

        reward_create_req.additional_properties = d
        return reward_create_req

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
