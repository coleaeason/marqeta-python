from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DepositAccountResponse")


@_attrs_define
class DepositAccountResponse:
    """
    Attributes:
        account_number (str):
        routing_number (str):
        token (str):
        allow_immediate_credit (bool | Unset):  Default: False.
        business_token (str | Unset):
        user_token (str | Unset):
    """

    account_number: str
    routing_number: str
    token: str
    allow_immediate_credit: bool | Unset = False
    business_token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        routing_number = self.routing_number

        token = self.token

        allow_immediate_credit = self.allow_immediate_credit

        business_token = self.business_token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_number": account_number,
                "routing_number": routing_number,
                "token": token,
            }
        )
        if allow_immediate_credit is not UNSET:
            field_dict["allow_immediate_credit"] = allow_immediate_credit
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_number = d.pop("account_number")

        routing_number = d.pop("routing_number")

        token = d.pop("token")

        allow_immediate_credit = d.pop("allow_immediate_credit", UNSET)

        business_token = d.pop("business_token", UNSET)

        user_token = d.pop("user_token", UNSET)

        deposit_account_response = cls(
            account_number=account_number,
            routing_number=routing_number,
            token=token,
            allow_immediate_credit=allow_immediate_credit,
            business_token=business_token,
            user_token=user_token,
        )

        deposit_account_response.additional_properties = d
        return deposit_account_response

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
