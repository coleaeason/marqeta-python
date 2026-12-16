from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_transition_request_channel import BusinessTransitionRequestChannel
from ..models.business_transition_request_reason_code import BusinessTransitionRequestReasonCode
from ..models.business_transition_request_status import BusinessTransitionRequestStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BusinessTransitionRequest")


@_attrs_define
class BusinessTransitionRequest:
    """
    Attributes:
        business_token (str):
        channel (BusinessTransitionRequestChannel):
        reason_code (BusinessTransitionRequestReasonCode):
        status (BusinessTransitionRequestStatus):
        idempotent_hash (str | Unset):
        reason (str | Unset):
        token (str | Unset):
    """

    business_token: str
    channel: BusinessTransitionRequestChannel
    reason_code: BusinessTransitionRequestReasonCode
    status: BusinessTransitionRequestStatus
    idempotent_hash: str | Unset = UNSET
    reason: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        business_token = self.business_token

        channel = self.channel.value

        reason_code = self.reason_code.value

        status = self.status.value

        idempotent_hash = self.idempotent_hash

        reason = self.reason

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "business_token": business_token,
                "channel": channel,
                "reason_code": reason_code,
                "status": status,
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
        business_token = d.pop("business_token")

        channel = BusinessTransitionRequestChannel(d.pop("channel"))

        reason_code = BusinessTransitionRequestReasonCode(d.pop("reason_code"))

        status = BusinessTransitionRequestStatus(d.pop("status"))

        idempotent_hash = d.pop("idempotentHash", UNSET)

        reason = d.pop("reason", UNSET)

        token = d.pop("token", UNSET)

        business_transition_request = cls(
            business_token=business_token,
            channel=channel,
            reason_code=reason_code,
            status=status,
            idempotent_hash=idempotent_hash,
            reason=reason,
            token=token,
        )

        business_transition_request.additional_properties = d
        return business_transition_request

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
