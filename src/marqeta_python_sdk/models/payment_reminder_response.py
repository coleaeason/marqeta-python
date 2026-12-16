from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentReminderResponse")


@_attrs_define
class PaymentReminderResponse:
    """Details of a payment reminder.

    Attributes:
        account_token (str | Unset): Token of the associated account.
        created_time (datetime.datetime | Unset): Date and time when the Billing Cycle was created on Marqeta's credit
            platform
        days_until_due (int | Unset): Days until payment cutoff date
        payment_cutoff_date (datetime.datetime | Unset): Last day a payment can be made before interest and fees are
            charged to the account.
        payment_due_date (datetime.datetime | Unset): Payment due date, based on the credit account settings.
        remaining_minimum_payment_due (float | Unset): Amount remaining on the latest statement's minimum payment, after
            it's adjusted for payments, returned payments, and applicable credits that occurred after the latest statement's
            closing date.
        statement_summary_token (UUID | Unset): Token of the associated statement summary
        token (str | Unset): Token of the payment reminder
    """

    account_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    days_until_due: int | Unset = UNSET
    payment_cutoff_date: datetime.datetime | Unset = UNSET
    payment_due_date: datetime.datetime | Unset = UNSET
    remaining_minimum_payment_due: float | Unset = UNSET
    statement_summary_token: UUID | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        days_until_due = self.days_until_due

        payment_cutoff_date: str | Unset = UNSET
        if not isinstance(self.payment_cutoff_date, Unset):
            payment_cutoff_date = self.payment_cutoff_date.isoformat()

        payment_due_date: str | Unset = UNSET
        if not isinstance(self.payment_due_date, Unset):
            payment_due_date = self.payment_due_date.isoformat()

        remaining_minimum_payment_due = self.remaining_minimum_payment_due

        statement_summary_token: str | Unset = UNSET
        if not isinstance(self.statement_summary_token, Unset):
            statement_summary_token = str(self.statement_summary_token)

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_token is not UNSET:
            field_dict["account_token"] = account_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if days_until_due is not UNSET:
            field_dict["days_until_due"] = days_until_due
        if payment_cutoff_date is not UNSET:
            field_dict["payment_cutoff_date"] = payment_cutoff_date
        if payment_due_date is not UNSET:
            field_dict["payment_due_date"] = payment_due_date
        if remaining_minimum_payment_due is not UNSET:
            field_dict["remaining_minimum_payment_due"] = remaining_minimum_payment_due
        if statement_summary_token is not UNSET:
            field_dict["statement_summary_token"] = statement_summary_token
        if token is not UNSET:
            field_dict["token"] = token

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

        days_until_due = d.pop("days_until_due", UNSET)

        _payment_cutoff_date = d.pop("payment_cutoff_date", UNSET)
        payment_cutoff_date: datetime.datetime | Unset
        if isinstance(_payment_cutoff_date, Unset):
            payment_cutoff_date = UNSET
        else:
            payment_cutoff_date = datetime.datetime.fromisoformat(_payment_cutoff_date)

        _payment_due_date = d.pop("payment_due_date", UNSET)
        payment_due_date: datetime.datetime | Unset
        if isinstance(_payment_due_date, Unset):
            payment_due_date = UNSET
        else:
            payment_due_date = datetime.datetime.fromisoformat(_payment_due_date)

        remaining_minimum_payment_due = d.pop("remaining_minimum_payment_due", UNSET)

        _statement_summary_token = d.pop("statement_summary_token", UNSET)
        statement_summary_token: UUID | Unset
        if isinstance(_statement_summary_token, Unset):
            statement_summary_token = UNSET
        else:
            statement_summary_token = UUID(_statement_summary_token)

        token = d.pop("token", UNSET)

        payment_reminder_response = cls(
            account_token=account_token,
            created_time=created_time,
            days_until_due=days_until_due,
            payment_cutoff_date=payment_cutoff_date,
            payment_due_date=payment_due_date,
            remaining_minimum_payment_due=remaining_minimum_payment_due,
            statement_summary_token=statement_summary_token,
            token=token,
        )

        payment_reminder_response.additional_properties = d
        return payment_reminder_response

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
