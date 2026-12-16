from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.direct_deposit_transition_request_channel import DirectDepositTransitionRequestChannel
from ..models.direct_deposit_transition_request_reason_code import DirectDepositTransitionRequestReasonCode
from ..models.direct_deposit_transition_request_state import DirectDepositTransitionRequestState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectDepositTransitionRequest")


@_attrs_define
class DirectDepositTransitionRequest:
    """
    Attributes:
        channel (DirectDepositTransitionRequestChannel):
        direct_deposit_token (str):
        reason (str):
        state (DirectDepositTransitionRequestState):
        idempotent_hash (str | Unset):
        reason_code (DirectDepositTransitionRequestReasonCode | Unset):
        token (str | Unset):
    """

    channel: DirectDepositTransitionRequestChannel
    direct_deposit_token: str
    reason: str
    state: DirectDepositTransitionRequestState
    idempotent_hash: str | Unset = UNSET
    reason_code: DirectDepositTransitionRequestReasonCode | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        direct_deposit_token = self.direct_deposit_token

        reason = self.reason

        state = self.state.value

        idempotent_hash = self.idempotent_hash

        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "direct_deposit_token": direct_deposit_token,
                "reason": reason,
                "state": state,
            }
        )
        if idempotent_hash is not UNSET:
            field_dict["idempotentHash"] = idempotent_hash
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = DirectDepositTransitionRequestChannel(d.pop("channel"))

        direct_deposit_token = d.pop("direct_deposit_token")

        reason = d.pop("reason")

        state = DirectDepositTransitionRequestState(d.pop("state"))

        idempotent_hash = d.pop("idempotentHash", UNSET)

        _reason_code = d.pop("reason_code", UNSET)
        reason_code: DirectDepositTransitionRequestReasonCode | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = DirectDepositTransitionRequestReasonCode(_reason_code)

        token = d.pop("token", UNSET)

        direct_deposit_transition_request = cls(
            channel=channel,
            direct_deposit_token=direct_deposit_token,
            reason=reason,
            state=state,
            idempotent_hash=idempotent_hash,
            reason_code=reason_code,
            token=token,
        )

        direct_deposit_transition_request.additional_properties = d
        return direct_deposit_transition_request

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
