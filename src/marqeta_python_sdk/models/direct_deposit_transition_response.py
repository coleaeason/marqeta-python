from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.direct_deposit_transition_response_channel import DirectDepositTransitionResponseChannel
from ..models.direct_deposit_transition_response_state import DirectDepositTransitionResponseState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectDepositTransitionResponse")


@_attrs_define
class DirectDepositTransitionResponse:
    """
    Attributes:
        channel (DirectDepositTransitionResponseChannel | Unset):
        created_time (datetime.datetime | Unset):
        direct_deposit_account_token (str | Unset):
        direct_deposit_token (str | Unset):
        reason (str | Unset):
        reason_code (str | Unset):
        state (DirectDepositTransitionResponseState | Unset):
        token (str | Unset):
        transaction_token (str | Unset):
        type_ (str | Unset):
    """

    channel: DirectDepositTransitionResponseChannel | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    direct_deposit_account_token: str | Unset = UNSET
    direct_deposit_token: str | Unset = UNSET
    reason: str | Unset = UNSET
    reason_code: str | Unset = UNSET
    state: DirectDepositTransitionResponseState | Unset = UNSET
    token: str | Unset = UNSET
    transaction_token: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        direct_deposit_account_token = self.direct_deposit_account_token

        direct_deposit_token = self.direct_deposit_token

        reason = self.reason

        reason_code = self.reason_code

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        token = self.token

        transaction_token = self.transaction_token

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if channel is not UNSET:
            field_dict["channel"] = channel
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if direct_deposit_account_token is not UNSET:
            field_dict["direct_deposit_account_token"] = direct_deposit_account_token
        if direct_deposit_token is not UNSET:
            field_dict["direct_deposit_token"] = direct_deposit_token
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if state is not UNSET:
            field_dict["state"] = state
        if token is not UNSET:
            field_dict["token"] = token
        if transaction_token is not UNSET:
            field_dict["transaction_token"] = transaction_token
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: DirectDepositTransitionResponseChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = DirectDepositTransitionResponseChannel(_channel)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        direct_deposit_account_token = d.pop("direct_deposit_account_token", UNSET)

        direct_deposit_token = d.pop("direct_deposit_token", UNSET)

        reason = d.pop("reason", UNSET)

        reason_code = d.pop("reason_code", UNSET)

        _state = d.pop("state", UNSET)
        state: DirectDepositTransitionResponseState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = DirectDepositTransitionResponseState(_state)

        token = d.pop("token", UNSET)

        transaction_token = d.pop("transaction_token", UNSET)

        type_ = d.pop("type", UNSET)

        direct_deposit_transition_response = cls(
            channel=channel,
            created_time=created_time,
            direct_deposit_account_token=direct_deposit_account_token,
            direct_deposit_token=direct_deposit_token,
            reason=reason,
            reason_code=reason_code,
            state=state,
            token=token,
            transaction_token=transaction_token,
            type_=type_,
        )

        direct_deposit_transition_response.additional_properties = d
        return direct_deposit_transition_response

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
