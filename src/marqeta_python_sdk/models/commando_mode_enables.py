from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommandoModeEnables")


@_attrs_define
class CommandoModeEnables:
    """
    Attributes:
        program_funding_source (str):
        auth_controls (list[str] | Unset):
        ignore_card_suspended_state (bool | Unset):  Default: False.
        use_cache_balance (bool | Unset):  Default: False.
        velocity_controls (list[str] | Unset):
    """

    program_funding_source: str
    auth_controls: list[str] | Unset = UNSET
    ignore_card_suspended_state: bool | Unset = False
    use_cache_balance: bool | Unset = False
    velocity_controls: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        program_funding_source = self.program_funding_source

        auth_controls: list[str] | Unset = UNSET
        if not isinstance(self.auth_controls, Unset):
            auth_controls = self.auth_controls

        ignore_card_suspended_state = self.ignore_card_suspended_state

        use_cache_balance = self.use_cache_balance

        velocity_controls: list[str] | Unset = UNSET
        if not isinstance(self.velocity_controls, Unset):
            velocity_controls = self.velocity_controls

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "program_funding_source": program_funding_source,
            }
        )
        if auth_controls is not UNSET:
            field_dict["auth_controls"] = auth_controls
        if ignore_card_suspended_state is not UNSET:
            field_dict["ignore_card_suspended_state"] = ignore_card_suspended_state
        if use_cache_balance is not UNSET:
            field_dict["use_cache_balance"] = use_cache_balance
        if velocity_controls is not UNSET:
            field_dict["velocity_controls"] = velocity_controls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        program_funding_source = d.pop("program_funding_source")

        auth_controls = cast(list[str], d.pop("auth_controls", UNSET))

        ignore_card_suspended_state = d.pop("ignore_card_suspended_state", UNSET)

        use_cache_balance = d.pop("use_cache_balance", UNSET)

        velocity_controls = cast(list[str], d.pop("velocity_controls", UNSET))

        commando_mode_enables = cls(
            program_funding_source=program_funding_source,
            auth_controls=auth_controls,
            ignore_card_suspended_state=ignore_card_suspended_state,
            use_cache_balance=use_cache_balance,
            velocity_controls=velocity_controls,
        )

        commando_mode_enables.additional_properties = d
        return commando_mode_enables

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
