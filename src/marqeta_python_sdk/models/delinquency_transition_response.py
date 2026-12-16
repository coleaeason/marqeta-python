from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.delinquency_status import DelinquencyStatus
from ..models.delinquency_transition_trigger_reason import DelinquencyTransitionTriggerReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="DelinquencyTransitionResponse")


@_attrs_define
class DelinquencyTransitionResponse:
    """Contains details of the account's delinquency state transition.

    Attributes:
        account_token (str): Unique identifier of the credit account.
        created_time (datetime.datetime): Date and time when the delinquency state transition was created on Marqeta's
            credit platform, in UTC.
        impact_time (datetime.datetime): Date and time when the triggering event impacted the account, in UTC.
        is_rolled_back (bool): A value of `true` indicates that the system invalidated and rolled back the delinquency
            transition.

            This is a temporary field that allows Marqeta to handle occasional cases of out-of-order processing.
            This can occur when two delinquency state transition webhooks are sent near-simultaneously.

            For example, if a credit and a payment that bring an account current are made around the same time, two
            delinquency state transitions are sent very close together.
            In these cases, one of the transitions is rolled back and invalidated.
            For the transition that is rolled back, `is_rolled_back` is `true` and the transition should be ignored.

            This field is temporary and to be deprecated when out-of-order processing is addressed in a future release.
        original_status (DelinquencyStatus): Delinquency status of an account.
        status (DelinquencyStatus): Delinquency status of an account.
        token (str): Unique identifier of the delinquency state transition.
        transition_trigger_reason (DelinquencyTransitionTriggerReason): Event that triggered an update to the account's
            delinquency state.
        transition_trigger_time (datetime.datetime): Date and time when the triggering event caused the account's
            delinquency state to transition, in UTC.

            For <</core-api/credit-account-journal-entries, journal entries>>, equivalent to `request_time`.
            For <</core-api/credit-account-statements#listStatementJournalEntries, statement journal entries>>, equivalent
            to `impact_time`,
        bucket_count (float | Unset): Number of buckets for the account after the triggering event occurred.
        current_due (float | Unset): Current amount that is due after the triggering event occurred.

            Equivalent to `current_due` for the account's most recent delinquency bucket.
            To retrieve delinquency buckets for an account, send a `GET` request to
            `/credit/accounts/{account_token}/delinquencystate`.
        oldest_payment_due_date (datetime.datetime | Unset): Payment due date of the account's oldest delinquency
            bucket, in UTC.

            Useful when used with the delinquency state transition's `created_time` to determine the total number of days a
            payment is past due.
        total_due (float | Unset): Total amount that is due after the triggering event occurred; the sum of
            `total_past_due` and `current_due`.

            Equivalent to `total_due` for the account's most recent delinquency bucket.
            To retrieve delinquency buckets for an account, send a `GET` request to
            `/credit/accounts/{account_token}/delinquencystate`.
        total_past_due (float | Unset): Total amount that is past due after the triggering event occurred.

            Equivalent to `past_due_carried_forward` for the account's most recent delinquency bucket.
            To retrieve delinquency buckets for an account, send a `GET` request to
            `/credit/accounts/{account_token}/delinquencystate`.
        updated_time (datetime.datetime | Unset): Date and time when the delinquency state transition was last updated
            on Marqeta's credit platform, in UTC.
    """

    account_token: str
    created_time: datetime.datetime
    impact_time: datetime.datetime
    is_rolled_back: bool
    original_status: DelinquencyStatus
    status: DelinquencyStatus
    token: str
    transition_trigger_reason: DelinquencyTransitionTriggerReason
    transition_trigger_time: datetime.datetime
    bucket_count: float | Unset = UNSET
    current_due: float | Unset = UNSET
    oldest_payment_due_date: datetime.datetime | Unset = UNSET
    total_due: float | Unset = UNSET
    total_past_due: float | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        created_time = self.created_time.isoformat()

        impact_time = self.impact_time.isoformat()

        is_rolled_back = self.is_rolled_back

        original_status = self.original_status.value

        status = self.status.value

        token = self.token

        transition_trigger_reason = self.transition_trigger_reason.value

        transition_trigger_time = self.transition_trigger_time.isoformat()

        bucket_count = self.bucket_count

        current_due = self.current_due

        oldest_payment_due_date: str | Unset = UNSET
        if not isinstance(self.oldest_payment_due_date, Unset):
            oldest_payment_due_date = self.oldest_payment_due_date.isoformat()

        total_due = self.total_due

        total_past_due = self.total_past_due

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "created_time": created_time,
                "impact_time": impact_time,
                "is_rolled_back": is_rolled_back,
                "original_status": original_status,
                "status": status,
                "token": token,
                "transition_trigger_reason": transition_trigger_reason,
                "transition_trigger_time": transition_trigger_time,
            }
        )
        if bucket_count is not UNSET:
            field_dict["bucket_count"] = bucket_count
        if current_due is not UNSET:
            field_dict["current_due"] = current_due
        if oldest_payment_due_date is not UNSET:
            field_dict["oldest_payment_due_date"] = oldest_payment_due_date
        if total_due is not UNSET:
            field_dict["total_due"] = total_due
        if total_past_due is not UNSET:
            field_dict["total_past_due"] = total_past_due
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        impact_time = datetime.datetime.fromisoformat(d.pop("impact_time"))

        is_rolled_back = d.pop("is_rolled_back")

        original_status = DelinquencyStatus(d.pop("original_status"))

        status = DelinquencyStatus(d.pop("status"))

        token = d.pop("token")

        transition_trigger_reason = DelinquencyTransitionTriggerReason(d.pop("transition_trigger_reason"))

        transition_trigger_time = datetime.datetime.fromisoformat(d.pop("transition_trigger_time"))

        bucket_count = d.pop("bucket_count", UNSET)

        current_due = d.pop("current_due", UNSET)

        _oldest_payment_due_date = d.pop("oldest_payment_due_date", UNSET)
        oldest_payment_due_date: datetime.datetime | Unset
        if isinstance(_oldest_payment_due_date, Unset):
            oldest_payment_due_date = UNSET
        else:
            oldest_payment_due_date = datetime.datetime.fromisoformat(_oldest_payment_due_date)

        total_due = d.pop("total_due", UNSET)

        total_past_due = d.pop("total_past_due", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        delinquency_transition_response = cls(
            account_token=account_token,
            created_time=created_time,
            impact_time=impact_time,
            is_rolled_back=is_rolled_back,
            original_status=original_status,
            status=status,
            token=token,
            transition_trigger_reason=transition_trigger_reason,
            transition_trigger_time=transition_trigger_time,
            bucket_count=bucket_count,
            current_due=current_due,
            oldest_payment_due_date=oldest_payment_due_date,
            total_due=total_due,
            total_past_due=total_past_due,
            updated_time=updated_time,
        )

        delinquency_transition_response.additional_properties = d
        return delinquency_transition_response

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
