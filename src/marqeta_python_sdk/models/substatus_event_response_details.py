from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.substatus_event_response_details_channel import SubstatusEventResponseDetailsChannel
from ..models.substatus_event_response_details_state import SubstatusEventResponseDetailsState
from ..types import UNSET, Unset

T = TypeVar("T", bound="SubstatusEventResponseDetails")


@_attrs_define
class SubstatusEventResponseDetails:
    """Details of an event related to a substatus.

    Attributes:
        channel (SubstatusEventResponseDetailsChannel): The channel through which the event occurred.
        created_time (datetime.datetime): Creation time of the event.
        effective_date (datetime.datetime): Effective date of the event, in UTC.
        state (SubstatusEventResponseDetailsState): The state of the event.
        created_by (str | Unset): User who created the substatus event.
        reason (str | Unset): Reason for the event.
    """

    channel: SubstatusEventResponseDetailsChannel
    created_time: datetime.datetime
    effective_date: datetime.datetime
    state: SubstatusEventResponseDetailsState
    created_by: str | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        created_time = self.created_time.isoformat()

        effective_date = self.effective_date.isoformat()

        state = self.state.value

        created_by = self.created_by

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "created_time": created_time,
                "effective_date": effective_date,
                "state": state,
            }
        )
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = SubstatusEventResponseDetailsChannel(d.pop("channel"))

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        effective_date = datetime.datetime.fromisoformat(d.pop("effective_date"))

        state = SubstatusEventResponseDetailsState(d.pop("state"))

        created_by = d.pop("created_by", UNSET)

        reason = d.pop("reason", UNSET)

        substatus_event_response_details = cls(
            channel=channel,
            created_time=created_time,
            effective_date=effective_date,
            state=state,
            created_by=created_by,
            reason=reason,
        )

        substatus_event_response_details.additional_properties = d
        return substatus_event_response_details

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
