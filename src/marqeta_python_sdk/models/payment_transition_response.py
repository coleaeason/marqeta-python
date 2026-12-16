from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_status import PaymentStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentTransitionResponse")


@_attrs_define
class PaymentTransitionResponse:
    """Response containing payment transition information.

    Attributes:
        account_token (str): Unique identifier of the credit account on which you want to transition a payment status.
        payment_token (str): Unique identifier of the payment whose status you want to transition.
        status (PaymentStatus): Current status of the payment or refund.
        token (str): Unique identifier of the payment status transition.
        created_time (datetime.datetime | Unset): Date and time when the payment transition was created on Marqeta's
            credit platform, in UTC.
    """

    account_token: str
    payment_token: str
    status: PaymentStatus
    token: str
    created_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        payment_token = self.payment_token

        status = self.status.value

        token = self.token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "payment_token": payment_token,
                "status": status,
                "token": token,
            }
        )
        if created_time is not UNSET:
            field_dict["created_time"] = created_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        payment_token = d.pop("payment_token")

        status = PaymentStatus(d.pop("status"))

        token = d.pop("token")

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        payment_transition_response = cls(
            account_token=account_token,
            payment_token=payment_token,
            status=status,
            token=token,
            created_time=created_time,
        )

        payment_transition_response.additional_properties = d
        return payment_transition_response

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
