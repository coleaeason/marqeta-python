from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_balance_balances import AccountBalanceBalances


T = TypeVar("T", bound="AccountBalance")


@_attrs_define
class AccountBalance:
    """
    Attributes:
        balances (AccountBalanceBalances | Unset):
        default_currency_code (str | Unset):
        description (str | Unset):
        impacted_amount (float | Unset):
        last_updated_time (datetime.datetime | Unset):
        token (str | Unset):
        type_ (str | Unset):
    """

    balances: AccountBalanceBalances | Unset = UNSET
    default_currency_code: str | Unset = UNSET
    description: str | Unset = UNSET
    impacted_amount: float | Unset = UNSET
    last_updated_time: datetime.datetime | Unset = UNSET
    token: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balances: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balances, Unset):
            balances = self.balances.to_dict()

        default_currency_code = self.default_currency_code

        description = self.description

        impacted_amount = self.impacted_amount

        last_updated_time: str | Unset = UNSET
        if not isinstance(self.last_updated_time, Unset):
            last_updated_time = self.last_updated_time.isoformat()

        token = self.token

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if balances is not UNSET:
            field_dict["balances"] = balances
        if default_currency_code is not UNSET:
            field_dict["default_currency_code"] = default_currency_code
        if description is not UNSET:
            field_dict["description"] = description
        if impacted_amount is not UNSET:
            field_dict["impacted_amount"] = impacted_amount
        if last_updated_time is not UNSET:
            field_dict["last_updated_time"] = last_updated_time
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_balance_balances import AccountBalanceBalances

        d = dict(src_dict)
        _balances = d.pop("balances", UNSET)
        balances: AccountBalanceBalances | Unset
        if isinstance(_balances, Unset):
            balances = UNSET
        else:
            balances = AccountBalanceBalances.from_dict(_balances)

        default_currency_code = d.pop("default_currency_code", UNSET)

        description = d.pop("description", UNSET)

        impacted_amount = d.pop("impacted_amount", UNSET)

        _last_updated_time = d.pop("last_updated_time", UNSET)
        last_updated_time: datetime.datetime | Unset
        if isinstance(_last_updated_time, Unset):
            last_updated_time = UNSET
        else:
            last_updated_time = datetime.datetime.fromisoformat(_last_updated_time)

        token = d.pop("token", UNSET)

        type_ = d.pop("type", UNSET)

        account_balance = cls(
            balances=balances,
            default_currency_code=default_currency_code,
            description=description,
            impacted_amount=impacted_amount,
            last_updated_time=last_updated_time,
            token=token,
            type_=type_,
        )

        account_balance.additional_properties = d
        return account_balance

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
