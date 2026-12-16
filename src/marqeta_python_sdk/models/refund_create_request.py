from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.refund_method import RefundMethod
from ..models.refund_type import RefundType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RefundCreateRequest")


@_attrs_define
class RefundCreateRequest:
    """Specifies the details of a refund creation request.

    Attributes:
        method (RefundMethod): Payment instrument used to issue the refund.
        type_ (RefundType): Type of refund.
        amount (float | Unset): Amount of the refund.

            The maximum refund amount is the amount that brings the account balance to $0.
            For example, $4000 is the maximum refund amount for a -$4000 account balance.
        currency_code (CurrencyCode | Unset): Valid three-digit link:https://www.iso.org/iso-4217-currency-
            codes.html[ISO 4217 currency code, window="_blank"].
        description (str | Unset): Description of the refund.
        payment_source_token (str | Unset): Unique identifier of the payment source that receives the refunded amount.
        token (str | Unset): Unique identifier of the refund.
    """

    method: RefundMethod
    type_: RefundType
    amount: float | Unset = UNSET
    currency_code: CurrencyCode | Unset = UNSET
    description: str | Unset = UNSET
    payment_source_token: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        type_ = self.type_.value

        amount = self.amount

        currency_code: str | Unset = UNSET
        if not isinstance(self.currency_code, Unset):
            currency_code = self.currency_code.value

        description = self.description

        payment_source_token = self.payment_source_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "type": type_,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if description is not UNSET:
            field_dict["description"] = description
        if payment_source_token is not UNSET:
            field_dict["payment_source_token"] = payment_source_token
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = RefundMethod(d.pop("method"))

        type_ = RefundType(d.pop("type"))

        amount = d.pop("amount", UNSET)

        _currency_code = d.pop("currency_code", UNSET)
        currency_code: CurrencyCode | Unset
        if isinstance(_currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = CurrencyCode(_currency_code)

        description = d.pop("description", UNSET)

        payment_source_token = d.pop("payment_source_token", UNSET)

        token = d.pop("token", UNSET)

        refund_create_request = cls(
            method=method,
            type_=type_,
            amount=amount,
            currency_code=currency_code,
            description=description,
            payment_source_token=payment_source_token,
            token=token,
        )

        refund_create_request.additional_properties = d
        return refund_create_request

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
