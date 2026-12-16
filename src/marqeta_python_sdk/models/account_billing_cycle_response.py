from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AccountBillingCycleResponse")


@_attrs_define
class AccountBillingCycleResponse:
    """Details of a billing cycle.

    Attributes:
        account_token (str): Token of the associated account.
        created_time (datetime.datetime): Date and time when the Billing Cycle was created on Marqeta's credit platform
        current_end_time (datetime.datetime): End time of the current billing cycle.
        current_payment_due_date (datetime.datetime): Payment due date for the current billing cycle.
        current_start_time (datetime.datetime): Start time of the current billing cycle.
        next_end_time (datetime.datetime): End time of the next billing cycle.
        next_payment_due_date (datetime.datetime): Payment due date for the next billing cycle.
        next_start_time (datetime.datetime): Start time of the next billing cycle.
        short_code (str): Unique identifier of the billing cycle's short code.
        updated_time (datetime.datetime): Date and time when the BillingCycle was last updated on Marqeta's credit
            platform
    """

    account_token: str
    created_time: datetime.datetime
    current_end_time: datetime.datetime
    current_payment_due_date: datetime.datetime
    current_start_time: datetime.datetime
    next_end_time: datetime.datetime
    next_payment_due_date: datetime.datetime
    next_start_time: datetime.datetime
    short_code: str
    updated_time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        created_time = self.created_time.isoformat()

        current_end_time = self.current_end_time.isoformat()

        current_payment_due_date = self.current_payment_due_date.isoformat()

        current_start_time = self.current_start_time.isoformat()

        next_end_time = self.next_end_time.isoformat()

        next_payment_due_date = self.next_payment_due_date.isoformat()

        next_start_time = self.next_start_time.isoformat()

        short_code = self.short_code

        updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "created_time": created_time,
                "current_end_time": current_end_time,
                "current_payment_due_date": current_payment_due_date,
                "current_start_time": current_start_time,
                "next_end_time": next_end_time,
                "next_payment_due_date": next_payment_due_date,
                "next_start_time": next_start_time,
                "short_code": short_code,
                "updated_time": updated_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        current_end_time = datetime.datetime.fromisoformat(d.pop("current_end_time"))

        current_payment_due_date = datetime.datetime.fromisoformat(d.pop("current_payment_due_date"))

        current_start_time = datetime.datetime.fromisoformat(d.pop("current_start_time"))

        next_end_time = datetime.datetime.fromisoformat(d.pop("next_end_time"))

        next_payment_due_date = datetime.datetime.fromisoformat(d.pop("next_payment_due_date"))

        next_start_time = datetime.datetime.fromisoformat(d.pop("next_start_time"))

        short_code = d.pop("short_code")

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        account_billing_cycle_response = cls(
            account_token=account_token,
            created_time=created_time,
            current_end_time=current_end_time,
            current_payment_due_date=current_payment_due_date,
            current_start_time=current_start_time,
            next_end_time=next_end_time,
            next_payment_due_date=next_payment_due_date,
            next_start_time=next_start_time,
            short_code=short_code,
            updated_time=updated_time,
        )

        account_billing_cycle_response.additional_properties = d
        return account_billing_cycle_response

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
