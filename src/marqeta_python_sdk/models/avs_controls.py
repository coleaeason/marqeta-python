from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avs_control_options import AvsControlOptions


T = TypeVar("T", bound="AvsControls")


@_attrs_define
class AvsControls:
    """
    Attributes:
        auth_messages (AvsControlOptions | Unset):
        av_messages (AvsControlOptions | Unset):
    """

    auth_messages: AvsControlOptions | Unset = UNSET
    av_messages: AvsControlOptions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auth_messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auth_messages, Unset):
            auth_messages = self.auth_messages.to_dict()

        av_messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.av_messages, Unset):
            av_messages = self.av_messages.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auth_messages is not UNSET:
            field_dict["auth_messages"] = auth_messages
        if av_messages is not UNSET:
            field_dict["av_messages"] = av_messages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avs_control_options import AvsControlOptions

        d = dict(src_dict)
        _auth_messages = d.pop("auth_messages", UNSET)
        auth_messages: AvsControlOptions | Unset
        if isinstance(_auth_messages, Unset):
            auth_messages = UNSET
        else:
            auth_messages = AvsControlOptions.from_dict(_auth_messages)

        _av_messages = d.pop("av_messages", UNSET)
        av_messages: AvsControlOptions | Unset
        if isinstance(_av_messages, Unset):
            av_messages = UNSET
        else:
            av_messages = AvsControlOptions.from_dict(_av_messages)

        avs_controls = cls(
            auth_messages=auth_messages,
            av_messages=av_messages,
        )

        avs_controls.additional_properties = d
        return avs_controls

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
