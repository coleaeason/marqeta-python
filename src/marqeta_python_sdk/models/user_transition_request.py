from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_transition_request_channel import UserTransitionRequestChannel
from ..models.user_transition_request_reason_code import UserTransitionRequestReasonCode
from ..models.user_transition_request_status import UserTransitionRequestStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="UserTransitionRequest")


@_attrs_define
class UserTransitionRequest:
    """
    Attributes:
        channel (UserTransitionRequestChannel): Mechanism by which the transaction was initiated.
        reason_code (UserTransitionRequestReasonCode): Identifies the standardized reason for the transition:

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
        status (UserTransitionRequestStatus): Specifies the new status of the user.
        user_token (str): Unique identifier of the user whose status you want to transition.
        idempotent_hash (str | Unset): Unique hashed value that identifies subsequent submissions of the user transition
            request.
        reason (str | Unset): Additional information about the status change.
        token (str | Unset): Unique identifier of the user transition.

            If you do not include a token, the system generates one automatically.
            This token is referenced in other API calls, so we recommend that you define a simple string that is easy to
            remember.
            This value cannot be updated.
    """

    channel: UserTransitionRequestChannel
    reason_code: UserTransitionRequestReasonCode
    status: UserTransitionRequestStatus
    user_token: str
    idempotent_hash: str | Unset = UNSET
    reason: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        reason_code = self.reason_code.value

        status = self.status.value

        user_token = self.user_token

        idempotent_hash = self.idempotent_hash

        reason = self.reason

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "reason_code": reason_code,
                "status": status,
                "user_token": user_token,
            }
        )
        if idempotent_hash is not UNSET:
            field_dict["idempotentHash"] = idempotent_hash
        if reason is not UNSET:
            field_dict["reason"] = reason
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = UserTransitionRequestChannel(d.pop("channel"))

        reason_code = UserTransitionRequestReasonCode(d.pop("reason_code"))

        status = UserTransitionRequestStatus(d.pop("status"))

        user_token = d.pop("user_token")

        idempotent_hash = d.pop("idempotentHash", UNSET)

        reason = d.pop("reason", UNSET)

        token = d.pop("token", UNSET)

        user_transition_request = cls(
            channel=channel,
            reason_code=reason_code,
            status=status,
            user_token=user_token,
            idempotent_hash=idempotent_hash,
            reason=reason,
            token=token,
        )

        user_transition_request.additional_properties = d
        return user_transition_request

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
