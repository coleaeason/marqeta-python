from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.substatus_create_req_resource_type import SubstatusCreateReqResourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.substatus_create_req_substatus_create_req_attributes import (
        SubstatusCreateReqSubstatusCreateReqAttributes,
    )
    from ..models.substatus_event import SubstatusEvent


T = TypeVar("T", bound="SubstatusCreateReq")


@_attrs_define
class SubstatusCreateReq:
    """Contains information relevant to creating a substatus.

    Attributes:
        events (list[SubstatusEvent]): List of events related to the substatus.
        resource_token (str): Unique identifier of the user or account or business for which you want to create a
            substatus.

            * Send a `GET` request to `/credit/accounts` to retrieve existing account tokens.
            * Send a `GET` request to `/users` to retrieve existing user tokens.
            * Send a `GET` request to `/business` to retrieve existing business tokens.
        resource_type (SubstatusCreateReqResourceType): Type of resource to which the substatus can be applied.
        substatus (str): Type of substatus.

            * `HARDSHIP`, `FRAUD`, `CEASE_AND_DESIST`, `BLOCKED`, and `OPT_OUT` can only be applied to the `ACCOUNT`
            resource type.
            * `MLA`, `SCRA` and `DECEASED` can only be applied to the `USER` resource type.
            * `POWER_OF_ATTORNEY` and `BANKRUPTCY` can be applied to either the `USER` or the `BUSINESS` resource type.
        attributes (list[SubstatusCreateReqSubstatusCreateReqAttributes] | Unset): Additional dynamic attributes related
            to the substatus.
            If the substatus is `BANKRUPTCY`, `SCRA` or `POWER_OF_ATTORNEY`, then attributes are required.
        token (str | Unset): Unique identifier of the credit substatus.
    """

    events: list[SubstatusEvent]
    resource_token: str
    resource_type: SubstatusCreateReqResourceType
    substatus: str
    attributes: list[SubstatusCreateReqSubstatusCreateReqAttributes] | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        resource_token = self.resource_token

        resource_type = self.resource_type.value

        substatus = self.substatus

        attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = []
            for attributes_item_data in self.attributes:
                attributes_item = attributes_item_data.to_dict()
                attributes.append(attributes_item)

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "events": events,
                "resource_token": resource_token,
                "resource_type": resource_type,
                "substatus": substatus,
            }
        )
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.substatus_create_req_substatus_create_req_attributes import (
            SubstatusCreateReqSubstatusCreateReqAttributes,
        )
        from ..models.substatus_event import SubstatusEvent

        d = dict(src_dict)
        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = SubstatusEvent.from_dict(events_item_data)

            events.append(events_item)

        resource_token = d.pop("resource_token")

        resource_type = SubstatusCreateReqResourceType(d.pop("resource_type"))

        substatus = d.pop("substatus")

        _attributes = d.pop("attributes", UNSET)
        attributes: list[SubstatusCreateReqSubstatusCreateReqAttributes] | Unset = UNSET
        if _attributes is not UNSET:
            attributes = []
            for attributes_item_data in _attributes:
                attributes_item = SubstatusCreateReqSubstatusCreateReqAttributes.from_dict(attributes_item_data)

                attributes.append(attributes_item)

        token = d.pop("token", UNSET)

        substatus_create_req = cls(
            events=events,
            resource_token=resource_token,
            resource_type=resource_type,
            substatus=substatus,
            attributes=attributes,
            token=token,
        )

        substatus_create_req.additional_properties = d
        return substatus_create_req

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
