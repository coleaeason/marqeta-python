from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_balance import AccountBalance


T = TypeVar("T", bound="AccountBalanceResponse")


@_attrs_define
class AccountBalanceResponse:
    """
    Attributes:
        account_balance (AccountBalance | Unset):
    """

    account_balance: AccountBalance | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_balance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_balance, Unset):
            account_balance = self.account_balance.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_balance is not UNSET:
            field_dict["account_balance"] = account_balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_balance import AccountBalance

        d = dict(src_dict)
        _account_balance = d.pop("account_balance", UNSET)
        account_balance: AccountBalance | Unset
        if isinstance(_account_balance, Unset):
            account_balance = UNSET
        else:
            account_balance = AccountBalance.from_dict(_account_balance)

        account_balance_response = cls(
            account_balance=account_balance,
        )

        account_balance_response.additional_properties = d
        return account_balance_response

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
