from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DelinquencyBucketResponse")


@_attrs_define
class DelinquencyBucketResponse:
    """One or more delinquency buckets for an account.
    Each delinquency bucket represents a billing cycle during which the account was delinquent.

        Attributes:
            bucket_number (int): Delinquency bucket number in the returned array.
                Delinquency buckets are returned from most recent to least; the most recent delinquency bucket is `1`.
            current_due (float): Current amount that is due for this delinquency bucket.
            days_past_due (int): Total number of days that the payment is past due for this delinquency bucket.
            past_due_carried_forward (float): Amount that is past due and carried forward from previous delinquency buckets.
            payment_due_date (datetime.datetime): Date that the payment was due for this delinquency bucket.
            total_due (float): Total amount that is due for this delinquency bucket; the sum of `past_due_carried_forward`
                and `current_due`.
    """

    bucket_number: int
    current_due: float
    days_past_due: int
    past_due_carried_forward: float
    payment_due_date: datetime.datetime
    total_due: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket_number = self.bucket_number

        current_due = self.current_due

        days_past_due = self.days_past_due

        past_due_carried_forward = self.past_due_carried_forward

        payment_due_date = self.payment_due_date.isoformat()

        total_due = self.total_due

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bucket_number": bucket_number,
                "current_due": current_due,
                "days_past_due": days_past_due,
                "past_due_carried_forward": past_due_carried_forward,
                "payment_due_date": payment_due_date,
                "total_due": total_due,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bucket_number = d.pop("bucket_number")

        current_due = d.pop("current_due")

        days_past_due = d.pop("days_past_due")

        past_due_carried_forward = d.pop("past_due_carried_forward")

        payment_due_date = datetime.datetime.fromisoformat(d.pop("payment_due_date"))

        total_due = d.pop("total_due")

        delinquency_bucket_response = cls(
            bucket_number=bucket_number,
            current_due=current_due,
            days_past_due=days_past_due,
            past_due_carried_forward=past_due_carried_forward,
            payment_due_date=payment_due_date,
            total_due=total_due,
        )

        delinquency_bucket_response.additional_properties = d
        return delinquency_bucket_response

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
