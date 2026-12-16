from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_transition_request_channel import CardTransitionRequestChannel
from ..models.card_transition_request_reason_code import CardTransitionRequestReasonCode
from ..models.card_transition_request_state import CardTransitionRequestState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.validations_request import ValidationsRequest


T = TypeVar("T", bound="CardTransitionRequest")


@_attrs_define
class CardTransitionRequest:
    """
    Attributes:
        card_token (str):
        channel (CardTransitionRequestChannel):
        state (CardTransitionRequestState):
        reason (str | Unset):
        reason_code (CardTransitionRequestReasonCode | Unset):
        sync_state_with_dwts (bool | Unset):
        token (str | Unset):
        validations (ValidationsRequest | Unset):
    """

    card_token: str
    channel: CardTransitionRequestChannel
    state: CardTransitionRequestState
    reason: str | Unset = UNSET
    reason_code: CardTransitionRequestReasonCode | Unset = UNSET
    sync_state_with_dwts: bool | Unset = UNSET
    token: str | Unset = UNSET
    validations: ValidationsRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        channel = self.channel.value

        state = self.state.value

        reason = self.reason

        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value

        sync_state_with_dwts = self.sync_state_with_dwts

        token = self.token

        validations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.validations, Unset):
            validations = self.validations.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
                "channel": channel,
                "state": state,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if sync_state_with_dwts is not UNSET:
            field_dict["sync_state_with_dwts"] = sync_state_with_dwts
        if token is not UNSET:
            field_dict["token"] = token
        if validations is not UNSET:
            field_dict["validations"] = validations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.validations_request import ValidationsRequest

        d = dict(src_dict)
        card_token = d.pop("card_token")

        channel = CardTransitionRequestChannel(d.pop("channel"))

        state = CardTransitionRequestState(d.pop("state"))

        reason = d.pop("reason", UNSET)

        _reason_code = d.pop("reason_code", UNSET)
        reason_code: CardTransitionRequestReasonCode | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = CardTransitionRequestReasonCode(_reason_code)

        sync_state_with_dwts = d.pop("sync_state_with_dwts", UNSET)

        token = d.pop("token", UNSET)

        _validations = d.pop("validations", UNSET)
        validations: ValidationsRequest | Unset
        if isinstance(_validations, Unset):
            validations = UNSET
        else:
            validations = ValidationsRequest.from_dict(_validations)

        card_transition_request = cls(
            card_token=card_token,
            channel=channel,
            state=state,
            reason=reason,
            reason_code=reason_code,
            sync_state_with_dwts=sync_state_with_dwts,
            token=token,
            validations=validations,
        )

        card_transition_request.additional_properties = d
        return card_transition_request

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
