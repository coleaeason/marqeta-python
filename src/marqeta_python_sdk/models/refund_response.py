from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.refund_method import RefundMethod
from ..models.refund_status import RefundStatus
from ..models.refund_type import RefundType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RefundResponse")


@_attrs_define
class RefundResponse:
    """Detailed refund response object.

    Attributes:
        account_token (str): Unique identifier of the account for which the refund is issued.
        amount (float): Amount of the refund.

            The maximum refund amount is the amount that brings the account balance to $0.
            For example, $4000 is the maximum refund amount for a -$4000 account balance.
        created_time (datetime.datetime): Date and time when the refund was created.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        method (RefundMethod): Payment instrument used to issue the refund.
        status (RefundStatus): Current status of the refund.
        token (str): Unique identifier of the refund.
        type_ (RefundType): Type of refund.
        updated_time (datetime.datetime): Date and time when the refund was last updated.
        description (str | Unset): Description of the refund.
        payment_source_token (str | Unset): Unique identifier of the payment source that receives the refunded amount.
    """

    account_token: str
    amount: float
    created_time: datetime.datetime
    currency_code: CurrencyCode
    method: RefundMethod
    status: RefundStatus
    token: str
    type_: RefundType
    updated_time: datetime.datetime
    description: str | Unset = UNSET
    payment_source_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code.value

        method = self.method.value

        status = self.status.value

        token = self.token

        type_ = self.type_.value

        updated_time = self.updated_time.isoformat()

        description = self.description

        payment_source_token = self.payment_source_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "method": method,
                "status": status,
                "token": token,
                "type": type_,
                "updated_time": updated_time,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if payment_source_token is not UNSET:
            field_dict["payment_source_token"] = payment_source_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        method = RefundMethod(d.pop("method"))

        status = RefundStatus(d.pop("status"))

        token = d.pop("token")

        type_ = RefundType(d.pop("type"))

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        description = d.pop("description", UNSET)

        payment_source_token = d.pop("payment_source_token", UNSET)

        refund_response = cls(
            account_token=account_token,
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            method=method,
            status=status,
            token=token,
            type_=type_,
            updated_time=updated_time,
            description=description,
            payment_source_token=payment_source_token,
        )

        refund_response.additional_properties = d
        return refund_response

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
