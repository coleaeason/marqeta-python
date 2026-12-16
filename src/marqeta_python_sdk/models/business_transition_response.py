from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_transition_response_channel import BusinessTransitionResponseChannel
from ..models.business_transition_response_reason_code import BusinessTransitionResponseReasonCode
from ..models.business_transition_response_status import BusinessTransitionResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.business_transition_response_metadata import BusinessTransitionResponseMetadata


T = TypeVar("T", bound="BusinessTransitionResponse")


@_attrs_define
class BusinessTransitionResponse:
    """
    Attributes:
        channel (BusinessTransitionResponseChannel):
        reason_code (BusinessTransitionResponseReasonCode):
        status (BusinessTransitionResponseStatus):
        token (str):
        business_token (str | Unset):
        created_time (datetime.datetime | Unset):
        created_timestamp (datetime.datetime | Unset):
        last_modified_time (datetime.datetime | Unset):
        metadata (BusinessTransitionResponseMetadata | Unset):
        reason (str | Unset):
    """

    channel: BusinessTransitionResponseChannel
    reason_code: BusinessTransitionResponseReasonCode
    status: BusinessTransitionResponseStatus
    token: str
    business_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    created_timestamp: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    metadata: BusinessTransitionResponseMetadata | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        reason_code = self.reason_code.value

        status = self.status.value

        token = self.token

        business_token = self.business_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        created_timestamp: str | Unset = UNSET
        if not isinstance(self.created_timestamp, Unset):
            created_timestamp = self.created_timestamp.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "reason_code": reason_code,
                "status": status,
                "token": token,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if created_timestamp is not UNSET:
            field_dict["created_timestamp"] = created_timestamp
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.business_transition_response_metadata import BusinessTransitionResponseMetadata

        d = dict(src_dict)
        channel = BusinessTransitionResponseChannel(d.pop("channel"))

        reason_code = BusinessTransitionResponseReasonCode(d.pop("reason_code"))

        status = BusinessTransitionResponseStatus(d.pop("status"))

        token = d.pop("token")

        business_token = d.pop("business_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _created_timestamp = d.pop("created_timestamp", UNSET)
        created_timestamp: datetime.datetime | Unset
        if isinstance(_created_timestamp, Unset):
            created_timestamp = UNSET
        else:
            created_timestamp = datetime.datetime.fromisoformat(_created_timestamp)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        _metadata = d.pop("metadata", UNSET)
        metadata: BusinessTransitionResponseMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = BusinessTransitionResponseMetadata.from_dict(_metadata)

        reason = d.pop("reason", UNSET)

        business_transition_response = cls(
            channel=channel,
            reason_code=reason_code,
            status=status,
            token=token,
            business_token=business_token,
            created_time=created_time,
            created_timestamp=created_timestamp,
            last_modified_time=last_modified_time,
            metadata=metadata,
            reason=reason,
        )

        business_transition_response.additional_properties = d
        return business_transition_response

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
