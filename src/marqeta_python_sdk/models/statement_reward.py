from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementReward")


@_attrs_define
class StatementReward:
    """Contains information on statement rewards.

    Attributes:
        created_time (datetime.datetime | Unset): Date and time when the statement reward was created on Marqeta's
            credit platform, in UTC.
        current_billing_cycle_reward (float | Unset): Amount of rewards received in the current billing cycle.
        previous_billing_cycle_reward (float | Unset): Amount of rewards received in the previous billing cycle.
        token (str | Unset): Unique identifier of the rewards for a specific statement.
    """

    created_time: datetime.datetime | Unset = UNSET
    current_billing_cycle_reward: float | Unset = UNSET
    previous_billing_cycle_reward: float | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        current_billing_cycle_reward = self.current_billing_cycle_reward

        previous_billing_cycle_reward = self.previous_billing_cycle_reward

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if current_billing_cycle_reward is not UNSET:
            field_dict["current_billing_cycle_reward"] = current_billing_cycle_reward
        if previous_billing_cycle_reward is not UNSET:
            field_dict["previous_billing_cycle_reward"] = previous_billing_cycle_reward
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        current_billing_cycle_reward = d.pop("current_billing_cycle_reward", UNSET)

        previous_billing_cycle_reward = d.pop("previous_billing_cycle_reward", UNSET)

        token = d.pop("token", UNSET)

        statement_reward = cls(
            created_time=created_time,
            current_billing_cycle_reward=current_billing_cycle_reward,
            previous_billing_cycle_reward=previous_billing_cycle_reward,
            token=token,
        )

        statement_reward.additional_properties = d
        return statement_reward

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
