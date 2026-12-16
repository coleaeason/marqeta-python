from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_balance import AccountBalance


T = TypeVar("T", bound="UserAccountsBalanceResponse")


@_attrs_define
class UserAccountsBalanceResponse:
    """
    Attributes:
        account_balances (list[AccountBalance]):
        user_token (str | Unset):
    """

    account_balances: list[AccountBalance]
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_balances = []
        for account_balances_item_data in self.account_balances:
            account_balances_item = account_balances_item_data.to_dict()
            account_balances.append(account_balances_item)

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_balances": account_balances,
            }
        )
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_balance import AccountBalance

        d = dict(src_dict)
        account_balances = []
        _account_balances = d.pop("account_balances")
        for account_balances_item_data in _account_balances:
            account_balances_item = AccountBalance.from_dict(account_balances_item_data)

            account_balances.append(account_balances_item)

        user_token = d.pop("user_token", UNSET)

        user_accounts_balance_response = cls(
            account_balances=account_balances,
            user_token=user_token,
        )

        user_accounts_balance_response.additional_properties = d
        return user_accounts_balance_response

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
