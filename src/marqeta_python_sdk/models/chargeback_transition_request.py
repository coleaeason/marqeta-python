from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.chargeback_transition_request_state import ChargebackTransitionRequestState
from ..types import UNSET, Unset

T = TypeVar("T", bound="ChargebackTransitionRequest")


@_attrs_define
class ChargebackTransitionRequest:
    """
    Attributes:
        chargeback_token (str):
        state (ChargebackTransitionRequestState):
        amount (float | Unset): Representment or prearbitration amount; this is for transitioning to Representment or
            Prearbitration only
        reason (str | Unset):
        regulation_type (str | Unset):
        token (str | Unset):
        type_ (str | Unset):
    """

    chargeback_token: str
    state: ChargebackTransitionRequestState
    amount: float | Unset = UNSET
    reason: str | Unset = UNSET
    regulation_type: str | Unset = UNSET
    token: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chargeback_token = self.chargeback_token

        state = self.state.value

        amount = self.amount

        reason = self.reason

        regulation_type = self.regulation_type

        token = self.token

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chargeback_token": chargeback_token,
                "state": state,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if reason is not UNSET:
            field_dict["reason"] = reason
        if regulation_type is not UNSET:
            field_dict["regulation_type"] = regulation_type
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chargeback_token = d.pop("chargeback_token")

        state = ChargebackTransitionRequestState(d.pop("state"))

        amount = d.pop("amount", UNSET)

        reason = d.pop("reason", UNSET)

        regulation_type = d.pop("regulation_type", UNSET)

        token = d.pop("token", UNSET)

        type_ = d.pop("type", UNSET)

        chargeback_transition_request = cls(
            chargeback_token=chargeback_token,
            state=state,
            amount=amount,
            reason=reason,
            regulation_type=regulation_type,
            token=token,
            type_=type_,
        )

        chargeback_transition_request.additional_properties = d
        return chargeback_transition_request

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
