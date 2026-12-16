from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_status import PaymentStatus
from ..models.refund_method import RefundMethod

T = TypeVar("T", bound="AccountCreditBalanceRefundResponse")


@_attrs_define
class AccountCreditBalanceRefundResponse:
    """Contains details on a credit balance refund.

    Attributes:
        account_token (str): Unique identifier of the credit account that needs the credit balance refund.
        amount (float): Amount of the credit balance refund.

            The maximum refund amount is the amount that brings the account balance to $0.
            For example, $4000 is the maximum refund amount for a -$4000 account balance.
        created_time (datetime.datetime): Date and time when the credit balance refund was created.
        description (str): Description for the credit credit balance refund.
        method (RefundMethod): Payment instrument used to issue the refund.
        status (PaymentStatus): Current status of the payment or refund.
        token (str): Unique identifier of the credit balance refund.

            If in the `detail_object`, unique identifier of the detail object.
        updated_time (datetime.datetime): Date and time when the credit balance refund was last updated.
    """

    account_token: str
    amount: float
    created_time: datetime.datetime
    description: str
    method: RefundMethod
    status: PaymentStatus
    token: str
    updated_time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        amount = self.amount

        created_time = self.created_time.isoformat()

        description = self.description

        method = self.method.value

        status = self.status.value

        token = self.token

        updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "created_time": created_time,
                "description": description,
                "method": method,
                "status": status,
                "token": token,
                "updated_time": updated_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        description = d.pop("description")

        method = RefundMethod(d.pop("method"))

        status = PaymentStatus(d.pop("status"))

        token = d.pop("token")

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        account_credit_balance_refund_response = cls(
            account_token=account_token,
            amount=amount,
            created_time=created_time,
            description=description,
            method=method,
            status=status,
            token=token,
            updated_time=updated_time,
        )

        account_credit_balance_refund_response.additional_properties = d
        return account_credit_balance_refund_response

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
