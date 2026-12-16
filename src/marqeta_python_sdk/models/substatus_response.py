from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.substatus_response_resource_type import SubstatusResponseResourceType
from ..models.substatus_response_state import SubstatusResponseState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.substatus_event_response_details import SubstatusEventResponseDetails
    from ..models.substatus_response_substatus_response_attributes import SubstatusResponseSubstatusResponseAttributes


T = TypeVar("T", bound="SubstatusResponse")


@_attrs_define
class SubstatusResponse:
    """Contains information about the substatus.

    Attributes:
        is_active (bool): Denotes whether a substatus is active.
        resource_token (str): Unique identifier of the resource.
        resource_type (SubstatusResponseResourceType): Type of resource to which the substatus is applied.
        state (SubstatusResponseState): Current state of the substatus.
        substatus (str): Type of substatus.
        token (str): Unique identifier of the credit substatus.
        attributes (list[SubstatusResponseSubstatusResponseAttributes] | Unset): Additional dynamic attributes related
            to the substatus.

            If the substatus is `BANKRUPTCY`, `SCRA`, or `POWER_OF_ATTORNEY`, then attributes are present.
        created_time (datetime.datetime | Unset): Date and time when the substatus was created on Marqeta's credit
            platform, in UTC.
        events (list[SubstatusEventResponseDetails] | Unset): List of events related to the substatus.
        updated_time (datetime.datetime | Unset): Date and time when the substatus was last updated on Marqeta's credit
            platform, in UTC.
    """

    is_active: bool
    resource_token: str
    resource_type: SubstatusResponseResourceType
    state: SubstatusResponseState
    substatus: str
    token: str
    attributes: list[SubstatusResponseSubstatusResponseAttributes] | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    events: list[SubstatusEventResponseDetails] | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_active = self.is_active

        resource_token = self.resource_token

        resource_type = self.resource_type.value

        state = self.state.value

        substatus = self.substatus

        token = self.token

        attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = []
            for attributes_item_data in self.attributes:
                attributes_item = attributes_item_data.to_dict()
                attributes.append(attributes_item)

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "is_active": is_active,
                "resource_token": resource_token,
                "resource_type": resource_type,
                "state": state,
                "substatus": substatus,
                "token": token,
            }
        )
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if events is not UNSET:
            field_dict["events"] = events
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.substatus_event_response_details import SubstatusEventResponseDetails
        from ..models.substatus_response_substatus_response_attributes import (
            SubstatusResponseSubstatusResponseAttributes,
        )

        d = dict(src_dict)
        is_active = d.pop("is_active")

        resource_token = d.pop("resource_token")

        resource_type = SubstatusResponseResourceType(d.pop("resource_type"))

        state = SubstatusResponseState(d.pop("state"))

        substatus = d.pop("substatus")

        token = d.pop("token")

        _attributes = d.pop("attributes", UNSET)
        attributes: list[SubstatusResponseSubstatusResponseAttributes] | Unset = UNSET
        if _attributes is not UNSET:
            attributes = []
            for attributes_item_data in _attributes:
                attributes_item = SubstatusResponseSubstatusResponseAttributes.from_dict(attributes_item_data)

                attributes.append(attributes_item)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _events = d.pop("events", UNSET)
        events: list[SubstatusEventResponseDetails] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = SubstatusEventResponseDetails.from_dict(events_item_data)

                events.append(events_item)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        substatus_response = cls(
            is_active=is_active,
            resource_token=resource_token,
            resource_type=resource_type,
            state=state,
            substatus=substatus,
            token=token,
            attributes=attributes,
            created_time=created_time,
            events=events,
            updated_time=updated_time,
        )

        substatus_response.additional_properties = d
        return substatus_response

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
