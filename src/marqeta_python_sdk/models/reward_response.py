from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.method import Method
from ..models.reward_type import RewardType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RewardResponse")


@_attrs_define
class RewardResponse:
    """
    Attributes:
        amount (float): Amount of the reward.
        created_time (datetime.datetime): Date and time when the reward was created on Marqeta's credit platform, in
            UTC.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        description (str): Description of the reward.
        token (str): Unique identifier of the reward.

            If in the `detail_object`, unique identifier of the detail object.
        type_ (RewardType): Type of reward.
        updated_time (datetime.datetime): Date and time when the reward was last updated on Marqeta's credit platform,
            in UTC.
        account_token (str | Unset): Unique identifier of the account on which the reward exists.
        applied_to_amount (float | Unset): Total amount to which a percentage reward method is applied (for example, if
            a 3% reward is applied to 100, then `100` is the `applied_to_amount` value).

            This field is not applicable for a flat fee method.

            Returned for auto-cash back reward types only.
        method (Method | Unset): Method, either a flat amount or a percentage.

            *NOTE:*
            Only `FLAT` is currently supported.
        note (str | Unset): Additional information about the reward.
        value (float | Unset): Value of the percentage or flat amount.

            Returned for auto-cash back reward types only.
    """

    amount: float
    created_time: datetime.datetime
    currency_code: CurrencyCode
    description: str
    token: str
    type_: RewardType
    updated_time: datetime.datetime
    account_token: str | Unset = UNSET
    applied_to_amount: float | Unset = UNSET
    method: Method | Unset = UNSET
    note: str | Unset = UNSET
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code.value

        description = self.description

        token = self.token

        type_ = self.type_.value

        updated_time = self.updated_time.isoformat()

        account_token = self.account_token

        applied_to_amount = self.applied_to_amount

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method.value

        note = self.note

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "description": description,
                "token": token,
                "type": type_,
                "updated_time": updated_time,
            }
        )
        if account_token is not UNSET:
            field_dict["account_token"] = account_token
        if applied_to_amount is not UNSET:
            field_dict["applied_to_amount"] = applied_to_amount
        if method is not UNSET:
            field_dict["method"] = method
        if note is not UNSET:
            field_dict["note"] = note
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        token = d.pop("token")

        type_ = RewardType(d.pop("type"))

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        account_token = d.pop("account_token", UNSET)

        applied_to_amount = d.pop("applied_to_amount", UNSET)

        _method = d.pop("method", UNSET)
        method: Method | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = Method(_method)

        note = d.pop("note", UNSET)

        value = d.pop("value", UNSET)

        reward_response = cls(
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            description=description,
            token=token,
            type_=type_,
            updated_time=updated_time,
            account_token=account_token,
            applied_to_amount=applied_to_amount,
            method=method,
            note=note,
            value=value,
        )

        reward_response.additional_properties = d
        return reward_response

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
