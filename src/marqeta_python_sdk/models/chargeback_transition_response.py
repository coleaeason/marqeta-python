from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.chargeback_transition_response_channel import ChargebackTransitionResponseChannel
from ..models.chargeback_transition_response_previous_state import ChargebackTransitionResponsePreviousState
from ..models.chargeback_transition_response_state import ChargebackTransitionResponseState
from ..models.chargeback_transition_response_type import ChargebackTransitionResponseType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ChargebackTransitionResponse")


@_attrs_define
class ChargebackTransitionResponse:
    """
    Attributes:
        channel (ChargebackTransitionResponseChannel):
        chargeback_token (str):
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        previous_state (ChargebackTransitionResponsePreviousState):
        state (ChargebackTransitionResponseState):
        token (str):
        type_ (ChargebackTransitionResponseType):
        amount (float | Unset):
        reason (str | Unset):
        transaction_token (str | Unset):
    """

    channel: ChargebackTransitionResponseChannel
    chargeback_token: str
    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    previous_state: ChargebackTransitionResponsePreviousState
    state: ChargebackTransitionResponseState
    token: str
    type_: ChargebackTransitionResponseType
    amount: float | Unset = UNSET
    reason: str | Unset = UNSET
    transaction_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        chargeback_token = self.chargeback_token

        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        previous_state = self.previous_state.value

        state = self.state.value

        token = self.token

        type_ = self.type_.value

        amount = self.amount

        reason = self.reason

        transaction_token = self.transaction_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "chargeback_token": chargeback_token,
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "previous_state": previous_state,
                "state": state,
                "token": token,
                "type": type_,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if reason is not UNSET:
            field_dict["reason"] = reason
        if transaction_token is not UNSET:
            field_dict["transaction_token"] = transaction_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = ChargebackTransitionResponseChannel(d.pop("channel"))

        chargeback_token = d.pop("chargeback_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        previous_state = ChargebackTransitionResponsePreviousState(d.pop("previous_state"))

        state = ChargebackTransitionResponseState(d.pop("state"))

        token = d.pop("token")

        type_ = ChargebackTransitionResponseType(d.pop("type"))

        amount = d.pop("amount", UNSET)

        reason = d.pop("reason", UNSET)

        transaction_token = d.pop("transaction_token", UNSET)

        chargeback_transition_response = cls(
            channel=channel,
            chargeback_token=chargeback_token,
            created_time=created_time,
            last_modified_time=last_modified_time,
            previous_state=previous_state,
            state=state,
            token=token,
            type_=type_,
            amount=amount,
            reason=reason,
            transaction_token=transaction_token,
        )

        chargeback_transition_response.additional_properties = d
        return chargeback_transition_response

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
