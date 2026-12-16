from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountSignupBonusProgressResponse")


@_attrs_define
class AccountSignupBonusProgressResponse:
    """
    Attributes:
        accrual_start_time (datetime.datetime): Date and time when the account started tracking spend accrued towards
            the signup bonus on Marqeta's credit platform, in UTC.
        maturity_time (datetime.datetime): Date and time when transactions must be posted by to be eligible towards
            signup bonus on Marqeta's credit platform, in UTC.
        target_spend (float): Minimum spend required to earn the signup bonus on Marqeta's credit platform within the
            given timeframe.
        total_spend (float): Total eligible spend accrued towards the signup bonus on Marqeta's credit platform at the
            time of retrieval if the signup bonus is still active.
        retrieval_time (datetime.datetime | Unset): Date and time when the account signup bonus progress was retrieved
            from Marqeta's credit platform, in UTC.
    """

    accrual_start_time: datetime.datetime
    maturity_time: datetime.datetime
    target_spend: float
    total_spend: float
    retrieval_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accrual_start_time = self.accrual_start_time.isoformat()

        maturity_time = self.maturity_time.isoformat()

        target_spend = self.target_spend

        total_spend = self.total_spend

        retrieval_time: str | Unset = UNSET
        if not isinstance(self.retrieval_time, Unset):
            retrieval_time = self.retrieval_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accrual_start_time": accrual_start_time,
                "maturity_time": maturity_time,
                "target_spend": target_spend,
                "total_spend": total_spend,
            }
        )
        if retrieval_time is not UNSET:
            field_dict["retrieval_time"] = retrieval_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accrual_start_time = datetime.datetime.fromisoformat(d.pop("accrual_start_time"))

        maturity_time = datetime.datetime.fromisoformat(d.pop("maturity_time"))

        target_spend = d.pop("target_spend")

        total_spend = d.pop("total_spend")

        _retrieval_time = d.pop("retrieval_time", UNSET)
        retrieval_time: datetime.datetime | Unset
        if isinstance(_retrieval_time, Unset):
            retrieval_time = UNSET
        else:
            retrieval_time = datetime.datetime.fromisoformat(_retrieval_time)

        account_signup_bonus_progress_response = cls(
            accrual_start_time=accrual_start_time,
            maturity_time=maturity_time,
            target_spend=target_spend,
            total_spend=total_spend,
            retrieval_time=retrieval_time,
        )

        account_signup_bonus_progress_response.additional_properties = d
        return account_signup_bonus_progress_response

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
