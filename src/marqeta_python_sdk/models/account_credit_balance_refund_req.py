from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.refund_method import RefundMethod
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountCreditBalanceRefundReq")


@_attrs_define
class AccountCreditBalanceRefundReq:
    """Contains details on a credit balance refund.

    Attributes:
        amount (float): Amount of the credit balance refund.

            The maximum refund amount is the amount that brings the account balance to $0.
            For example, $4000 is the maximum refund amount for a -$4000 account balance.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        description (str): Description for the credit balance refund.
        method (RefundMethod): Payment instrument used to issue the refund.
        token (str | Unset): Unique identifier of the credit balance refund.
    """

    amount: float
    currency_code: CurrencyCode
    description: str
    method: RefundMethod
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code.value

        description = self.description

        method = self.method.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "description": description,
                "method": method,
            }
        )
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        method = RefundMethod(d.pop("method"))

        token = d.pop("token", UNSET)

        account_credit_balance_refund_req = cls(
            amount=amount,
            currency_code=currency_code,
            description=description,
            method=method,
            token=token,
        )

        account_credit_balance_refund_req.additional_properties = d
        return account_credit_balance_refund_req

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
