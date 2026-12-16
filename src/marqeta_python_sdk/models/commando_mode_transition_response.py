from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commando_mode_nested_transition import CommandoModeNestedTransition


T = TypeVar("T", bound="CommandoModeTransitionResponse")


@_attrs_define
class CommandoModeTransitionResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        commando_mode_token (str | Unset):
        name (str | Unset):
        token (str | Unset):
        transition (CommandoModeNestedTransition | Unset):
        type_ (str | Unset):
    """

    created_time: datetime.datetime
    commando_mode_token: str | Unset = UNSET
    name: str | Unset = UNSET
    token: str | Unset = UNSET
    transition: CommandoModeNestedTransition | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        commando_mode_token = self.commando_mode_token

        name = self.name

        token = self.token

        transition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transition, Unset):
            transition = self.transition.to_dict()

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
            }
        )
        if commando_mode_token is not UNSET:
            field_dict["commando_mode_token"] = commando_mode_token
        if name is not UNSET:
            field_dict["name"] = name
        if token is not UNSET:
            field_dict["token"] = token
        if transition is not UNSET:
            field_dict["transition"] = transition
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commando_mode_nested_transition import CommandoModeNestedTransition

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        commando_mode_token = d.pop("commando_mode_token", UNSET)

        name = d.pop("name", UNSET)

        token = d.pop("token", UNSET)

        _transition = d.pop("transition", UNSET)
        transition: CommandoModeNestedTransition | Unset
        if isinstance(_transition, Unset):
            transition = UNSET
        else:
            transition = CommandoModeNestedTransition.from_dict(_transition)

        type_ = d.pop("type", UNSET)

        commando_mode_transition_response = cls(
            created_time=created_time,
            commando_mode_token=commando_mode_token,
            name=name,
            token=token,
            transition=transition,
            type_=type_,
        )

        commando_mode_transition_response.additional_properties = d
        return commando_mode_transition_response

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
