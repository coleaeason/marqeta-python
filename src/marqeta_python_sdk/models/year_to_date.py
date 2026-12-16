from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="YearToDate")


@_attrs_define
class YearToDate:
    """Contains information about year-to-date totals for an account.

    Attributes:
        account_token (str): Unique identifier of the associated credit account.
        statement_token (UUID): Unique identifier of the statement summary from which to retrieve year-to-date totals.
        total_fees (float): Total fees charged year-to-date.
        total_interest (float): Total interest charged year-to-date.
        created_time (datetime.datetime | Unset): Date and time when the year-to-date total was created on Marqeta's
            credit platform, in UTC.
        token (UUID | Unset): Unique identifier of the year-to-date total.
    """

    account_token: str
    statement_token: UUID
    total_fees: float
    total_interest: float
    created_time: datetime.datetime | Unset = UNSET
    token: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        statement_token = str(self.statement_token)

        total_fees = self.total_fees

        total_interest = self.total_interest

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        token: str | Unset = UNSET
        if not isinstance(self.token, Unset):
            token = str(self.token)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "statement_token": statement_token,
                "total_fees": total_fees,
                "total_interest": total_interest,
            }
        )
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        statement_token = UUID(d.pop("statement_token"))

        total_fees = d.pop("total_fees")

        total_interest = d.pop("total_interest")

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _token = d.pop("token", UNSET)
        token: UUID | Unset
        if isinstance(_token, Unset):
            token = UNSET
        else:
            token = UUID(_token)

        year_to_date = cls(
            account_token=account_token,
            statement_token=statement_token,
            total_fees=total_fees,
            total_interest=total_interest,
            created_time=created_time,
            token=token,
        )

        year_to_date.additional_properties = d
        return year_to_date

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
