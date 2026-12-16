from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delinquency_bucket_response import DelinquencyBucketResponse


T = TypeVar("T", bound="DelinquencyStateResponse")


@_attrs_define
class DelinquencyStateResponse:
    """Contains details of the delinquency state of an account.

    Attributes:
        account_token (str): Unique identifier of the credit account.
        current_due (float): Amount that is due for the current billing cycle.
        is_delinquent (bool): A value of `true` indicates that the account is currently delinquent.
        total_days_past_due (int): Total number of days that the account is past due.
        total_due (float): Total amount that is due for the current billing cycle; the sum of `total_past_due_amount`
            and `current_due_amount`.
        total_past_due (float): Total amount that is past due.
        buckets (list[DelinquencyBucketResponse] | Unset): One or more delinquency buckets for an account.
            Each delinquency bucket represents a billing cycle during which the account was delinquent.
        date_account_current (datetime.datetime | None | Unset): Date and time when the account was last made current on
            the Marqeta platform, in UTC.

            If the account was never delinquent, this field returns the date and time the account was created on the Marqeta
            platform, in UTC.

            If `is_delinquent` is `true`, a null value is returned.
        date_account_delinquent (datetime.datetime | None | Unset): Date and time when the account last fell delinquent
            on the Marqeta platform, in UTC.

            If `is_delinquent` is `false`, a null value is returned.
        delinquent_days_past_statement_end_date (int | Unset): Total number of days that the account is past the oldest
            bucket's statement end date.
    """

    account_token: str
    current_due: float
    is_delinquent: bool
    total_days_past_due: int
    total_due: float
    total_past_due: float
    buckets: list[DelinquencyBucketResponse] | Unset = UNSET
    date_account_current: datetime.datetime | None | Unset = UNSET
    date_account_delinquent: datetime.datetime | None | Unset = UNSET
    delinquent_days_past_statement_end_date: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        current_due = self.current_due

        is_delinquent = self.is_delinquent

        total_days_past_due = self.total_days_past_due

        total_due = self.total_due

        total_past_due = self.total_past_due

        buckets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.buckets, Unset):
            buckets = []
            for buckets_item_data in self.buckets:
                buckets_item = buckets_item_data.to_dict()
                buckets.append(buckets_item)

        date_account_current: None | str | Unset
        if isinstance(self.date_account_current, Unset):
            date_account_current = UNSET
        elif isinstance(self.date_account_current, datetime.datetime):
            date_account_current = self.date_account_current.isoformat()
        else:
            date_account_current = self.date_account_current

        date_account_delinquent: None | str | Unset
        if isinstance(self.date_account_delinquent, Unset):
            date_account_delinquent = UNSET
        elif isinstance(self.date_account_delinquent, datetime.datetime):
            date_account_delinquent = self.date_account_delinquent.isoformat()
        else:
            date_account_delinquent = self.date_account_delinquent

        delinquent_days_past_statement_end_date = self.delinquent_days_past_statement_end_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "current_due": current_due,
                "is_delinquent": is_delinquent,
                "total_days_past_due": total_days_past_due,
                "total_due": total_due,
                "total_past_due": total_past_due,
            }
        )
        if buckets is not UNSET:
            field_dict["buckets"] = buckets
        if date_account_current is not UNSET:
            field_dict["date_account_current"] = date_account_current
        if date_account_delinquent is not UNSET:
            field_dict["date_account_delinquent"] = date_account_delinquent
        if delinquent_days_past_statement_end_date is not UNSET:
            field_dict["delinquent_days_past_statement_end_date"] = delinquent_days_past_statement_end_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delinquency_bucket_response import DelinquencyBucketResponse

        d = dict(src_dict)
        account_token = d.pop("account_token")

        current_due = d.pop("current_due")

        is_delinquent = d.pop("is_delinquent")

        total_days_past_due = d.pop("total_days_past_due")

        total_due = d.pop("total_due")

        total_past_due = d.pop("total_past_due")

        _buckets = d.pop("buckets", UNSET)
        buckets: list[DelinquencyBucketResponse] | Unset = UNSET
        if _buckets is not UNSET:
            buckets = []
            for buckets_item_data in _buckets:
                buckets_item = DelinquencyBucketResponse.from_dict(buckets_item_data)

                buckets.append(buckets_item)

        def _parse_date_account_current(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_account_current_type_0 = datetime.datetime.fromisoformat(data)

                return date_account_current_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_account_current = _parse_date_account_current(d.pop("date_account_current", UNSET))

        def _parse_date_account_delinquent(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_account_delinquent_type_0 = datetime.datetime.fromisoformat(data)

                return date_account_delinquent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_account_delinquent = _parse_date_account_delinquent(d.pop("date_account_delinquent", UNSET))

        delinquent_days_past_statement_end_date = d.pop("delinquent_days_past_statement_end_date", UNSET)

        delinquency_state_response = cls(
            account_token=account_token,
            current_due=current_due,
            is_delinquent=is_delinquent,
            total_days_past_due=total_days_past_due,
            total_due=total_due,
            total_past_due=total_past_due,
            buckets=buckets,
            date_account_current=date_account_current,
            date_account_delinquent=date_account_delinquent,
            delinquent_days_past_statement_end_date=delinquent_days_past_statement_end_date,
        )

        delinquency_state_response.additional_properties = d
        return delinquency_state_response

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
