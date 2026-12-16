from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hold_increase import HoldIncrease


T = TypeVar("T", bound="AuthControls")


@_attrs_define
class AuthControls:
    """
    Attributes:
        hold_expiration_days (int | Unset):  Default: 7.
        hold_increase (HoldIncrease | Unset):
    """

    hold_expiration_days: int | Unset = 7
    hold_increase: HoldIncrease | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hold_expiration_days = self.hold_expiration_days

        hold_increase: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hold_increase, Unset):
            hold_increase = self.hold_increase.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hold_expiration_days is not UNSET:
            field_dict["hold_expiration_days"] = hold_expiration_days
        if hold_increase is not UNSET:
            field_dict["hold_increase"] = hold_increase

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hold_increase import HoldIncrease

        d = dict(src_dict)
        hold_expiration_days = d.pop("hold_expiration_days", UNSET)

        _hold_increase = d.pop("hold_increase", UNSET)
        hold_increase: HoldIncrease | Unset
        if isinstance(_hold_increase, Unset):
            hold_increase = UNSET
        else:
            hold_increase = HoldIncrease.from_dict(_hold_increase)

        auth_controls = cls(
            hold_expiration_days=hold_expiration_days,
            hold_increase=hold_increase,
        )

        auth_controls.additional_properties = d
        return auth_controls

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
