from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Fee")


@_attrs_define
class Fee:
    """Contains details about the fee.

    Attributes:
        amount (float): Amount of the fee.
        created_time (datetime.datetime): Date and time when the `fees` object was created, in UTC.
        currency_code (str): Three-digit ISO 4217 currency code.
        last_modified_time (datetime.datetime): Date and time when the `fees` object was last modified, in UTC.
        name (str): Name of the fee.
        token (str): Unique identifier of the `fees` object.
        memo (str | Unset): Optional property to be used as Dispaly field when the fee is applied 255 char max
        tags (str | Unset): Descriptive metadata about the fee.
    """

    amount: float
    created_time: datetime.datetime
    currency_code: str
    last_modified_time: datetime.datetime
    name: str
    token: str
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code

        last_modified_time = self.last_modified_time.isoformat()

        name = self.name

        token = self.token

        memo = self.memo

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "last_modified_time": last_modified_time,
                "name": name,
                "token": token,
            }
        )
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = d.pop("currency_code")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        name = d.pop("name")

        token = d.pop("token")

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        fee = cls(
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            last_modified_time=last_modified_time,
            name=name,
            token=token,
            memo=memo,
            tags=tags,
        )

        fee.additional_properties = d
        return fee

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
