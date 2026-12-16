from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LinkedAccountBalanceResponse")


@_attrs_define
class LinkedAccountBalanceResponse:
    """
    Attributes:
        account_balance (float | Unset):
        available_balance (float | Unset):
        balance_iso_currency_code (str | Unset):
        created_time (datetime.datetime | Unset):
        last_modified_time (datetime.datetime | Unset):
        processor_token (str | Unset):
    """

    account_balance: float | Unset = UNSET
    available_balance: float | Unset = UNSET
    balance_iso_currency_code: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    processor_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_balance = self.account_balance

        available_balance = self.available_balance

        balance_iso_currency_code = self.balance_iso_currency_code

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        processor_token = self.processor_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_balance is not UNSET:
            field_dict["account_balance"] = account_balance
        if available_balance is not UNSET:
            field_dict["available_balance"] = available_balance
        if balance_iso_currency_code is not UNSET:
            field_dict["balance_iso_currency_code"] = balance_iso_currency_code
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if processor_token is not UNSET:
            field_dict["processor_token"] = processor_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_balance = d.pop("account_balance", UNSET)

        available_balance = d.pop("available_balance", UNSET)

        balance_iso_currency_code = d.pop("balance_iso_currency_code", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        processor_token = d.pop("processor_token", UNSET)

        linked_account_balance_response = cls(
            account_balance=account_balance,
            available_balance=available_balance,
            balance_iso_currency_code=balance_iso_currency_code,
            created_time=created_time,
            last_modified_time=last_modified_time,
            processor_token=processor_token,
        )

        linked_account_balance_response.additional_properties = d
        return linked_account_balance_response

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
