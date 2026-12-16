from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_transition_response_channel import UserTransitionResponseChannel
from ..models.user_transition_response_reason_code import UserTransitionResponseReasonCode
from ..models.user_transition_response_status import UserTransitionResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user_transition_response_metadata import UserTransitionResponseMetadata


T = TypeVar("T", bound="UserTransitionResponse")


@_attrs_define
class UserTransitionResponse:
    """
    Attributes:
        channel (UserTransitionResponseChannel): Mechanism by which the transaction was initiated.
        reason_code (UserTransitionResponseReasonCode): Identifies the standardized reason for the transition:

            *00:* Object activated for the first time.

            *01:* Requested by you.

            *02:* Inactivity over time.

            *03:* This address cannot accept mail or the addressee is unknown.

            *04:* Negative account balance.

            *05:* Account under review.

            *06:* Suspicious activity was identified.

            *07:* Activity outside the program parameters was identified.

            *08:* Confirmed fraud was identified.

            *09:* Matched with an Office of Foreign Assets Control list.

            *10:* Card was reported lost.

            *11:* Card information was cloned.

            *12:* Account or card information was compromised.

            *13:* Temporary status change while on hold/leave.

            *14:* Initiated by Marqeta.

            *15:* Initiated by issuer.

            *16:* Card expired.

            *17:* Failed KYC.

            *18:* Changed to `ACTIVE` because information was properly validated.

            *19:* Changed to `ACTIVE` because account activity was properly validated.

            *20:* Change occurred prior to the normalization of reason codes.

            *21:* Initiated by a third party, often a digital wallet provider.

            *22:* PIN retry limit reached.

            *23:* Card was reported stolen.

            *24:* Address issue.

            *25:* Name issue.

            *26:* SSN issue.

            *27:* DOB issue.

            *28:* Email issue.

            *29:* Phone issue.

            *30:* Account/fulfillment mismatch.

            *31:* Other reason.

            *86:* Notification of death.
        status (UserTransitionResponseStatus): Specifies the new status of the user.
        token (str): Unique identifier of the user transition.
        created_time (datetime.datetime | Unset): Date and time when the resource was created, in UTC.
        created_timestamp (datetime.datetime | Unset): Date and time when the resource was created.
            Expressed in UTC, with millisecond precision.
        last_modified_time (datetime.datetime | Unset): Date and time when the resource was last modified, in UTC.
        metadata (UserTransitionResponseMetadata | Unset): Associates customer-injected metadata with the user.
            Returned if part of the call to `POST /users`.
        reason (str | Unset): Additional information about the status change.
        user_token (str | Unset): Unique identifier of the user whose status was transitioned.
    """

    channel: UserTransitionResponseChannel
    reason_code: UserTransitionResponseReasonCode
    status: UserTransitionResponseStatus
    token: str
    created_time: datetime.datetime | Unset = UNSET
    created_timestamp: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    metadata: UserTransitionResponseMetadata | Unset = UNSET
    reason: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        reason_code = self.reason_code.value

        status = self.status.value

        token = self.token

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

        user_token = self.user_token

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
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_transition_response_metadata import UserTransitionResponseMetadata

        d = dict(src_dict)
        channel = UserTransitionResponseChannel(d.pop("channel"))

        reason_code = UserTransitionResponseReasonCode(d.pop("reason_code"))

        status = UserTransitionResponseStatus(d.pop("status"))

        token = d.pop("token")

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
        metadata: UserTransitionResponseMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UserTransitionResponseMetadata.from_dict(_metadata)

        reason = d.pop("reason", UNSET)

        user_token = d.pop("user_token", UNSET)

        user_transition_response = cls(
            channel=channel,
            reason_code=reason_code,
            status=status,
            token=token,
            created_time=created_time,
            created_timestamp=created_timestamp,
            last_modified_time=last_modified_time,
            metadata=metadata,
            reason=reason,
            user_token=user_token,
        )

        user_transition_response.additional_properties = d
        return user_transition_response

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
