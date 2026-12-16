from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.direct_deposit_account_transition_request_channel import DirectDepositAccountTransitionRequestChannel
from ..models.direct_deposit_account_transition_request_state import DirectDepositAccountTransitionRequestState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectDepositAccountTransitionRequest")


@_attrs_define
class DirectDepositAccountTransitionRequest:
    """
    Attributes:
        account_token (str):
        channel (DirectDepositAccountTransitionRequestChannel):
        reason (str | Unset):
        state (DirectDepositAccountTransitionRequestState | Unset):
        token (str | Unset):
    """

    account_token: str
    channel: DirectDepositAccountTransitionRequestChannel
    reason: str | Unset = UNSET
    state: DirectDepositAccountTransitionRequestState | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        channel = self.channel.value

        reason = self.reason

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "channel": channel,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if state is not UNSET:
            field_dict["state"] = state
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        channel = DirectDepositAccountTransitionRequestChannel(d.pop("channel"))

        reason = d.pop("reason", UNSET)

        _state = d.pop("state", UNSET)
        state: DirectDepositAccountTransitionRequestState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = DirectDepositAccountTransitionRequestState(_state)

        token = d.pop("token", UNSET)

        direct_deposit_account_transition_request = cls(
            account_token=account_token,
            channel=channel,
            reason=reason,
            state=state,
            token=token,
        )

        direct_deposit_account_transition_request.additional_properties = d
        return direct_deposit_account_transition_request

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
