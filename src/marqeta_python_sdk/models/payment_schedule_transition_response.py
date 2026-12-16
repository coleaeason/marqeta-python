from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_schedule_status import PaymentScheduleStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentScheduleTransitionResponse")


@_attrs_define
class PaymentScheduleTransitionResponse:
    """A payment schedule transition on a credit account.

    Attributes:
        account_token (str | Unset): Unique identifier of the credit account on which to transition a payment schedule.

            Send a `GET` request to `/credit/accounts` to retrieve existing credit account tokens.
        created_time (datetime.datetime | Unset): Date and time when the payment schedule transition was created on
            Marqeta's credit platform, in UTC.
        payment_schedule_token (str | Unset): Unique identifier of the payment schedule whose status is to transition.

            Send a `GET` request to `/credit/accounts/{account_token}/paymentschedules` to retrieve existing payment
            schedule tokens.
        status (PaymentScheduleStatus | Unset): Status of the payment schedule.
        token (str | Unset): Unique identifier of the payment schedule transition.
        updated_time (datetime.datetime | Unset): Date and time when the payment schedule transition was last updated on
            Marqeta's credit platform, in UTC.
    """

    account_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    payment_schedule_token: str | Unset = UNSET
    status: PaymentScheduleStatus | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        payment_schedule_token = self.payment_schedule_token

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_token is not UNSET:
            field_dict["account_token"] = account_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if payment_schedule_token is not UNSET:
            field_dict["payment_schedule_token"] = payment_schedule_token
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        payment_schedule_token = d.pop("payment_schedule_token", UNSET)

        _status = d.pop("status", UNSET)
        status: PaymentScheduleStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PaymentScheduleStatus(_status)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        payment_schedule_transition_response = cls(
            account_token=account_token,
            created_time=created_time,
            payment_schedule_token=payment_schedule_token,
            status=status,
            token=token,
            updated_time=updated_time,
        )

        payment_schedule_transition_response.additional_properties = d
        return payment_schedule_transition_response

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
