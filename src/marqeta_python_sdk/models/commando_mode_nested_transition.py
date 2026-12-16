from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.commando_mode_nested_transition_channel import CommandoModeNestedTransitionChannel
from ..types import UNSET, Unset

T = TypeVar("T", bound="CommandoModeNestedTransition")


@_attrs_define
class CommandoModeNestedTransition:
    """
    Attributes:
        channel (CommandoModeNestedTransitionChannel):
        commando_enabled (bool):  Default: False.
        reason (str | Unset):
        username (str | Unset):
    """

    channel: CommandoModeNestedTransitionChannel
    commando_enabled: bool = False
    reason: str | Unset = UNSET
    username: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        commando_enabled = self.commando_enabled

        reason = self.reason

        username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "commando_enabled": commando_enabled,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = CommandoModeNestedTransitionChannel(d.pop("channel"))

        commando_enabled = d.pop("commando_enabled")

        reason = d.pop("reason", UNSET)

        username = d.pop("username", UNSET)

        commando_mode_nested_transition = cls(
            channel=channel,
            commando_enabled=commando_enabled,
            reason=reason,
            username=username,
        )

        commando_mode_nested_transition.additional_properties = d
        return commando_mode_nested_transition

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
