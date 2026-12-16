from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.auth_controls import AuthControls


T = TypeVar("T", bound="MCCConfig")


@_attrs_define
class MCCConfig:
    """
    Attributes:
        authorization_controls (AuthControls | Unset):
    """

    authorization_controls: AuthControls | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        authorization_controls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.authorization_controls, Unset):
            authorization_controls = self.authorization_controls.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if authorization_controls is not UNSET:
            field_dict["authorization_controls"] = authorization_controls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auth_controls import AuthControls

        d = dict(src_dict)
        _authorization_controls = d.pop("authorization_controls", UNSET)
        authorization_controls: AuthControls | Unset
        if isinstance(_authorization_controls, Unset):
            authorization_controls = UNSET
        else:
            authorization_controls = AuthControls.from_dict(_authorization_controls)

        mcc_config = cls(
            authorization_controls=authorization_controls,
        )

        mcc_config.additional_properties = d
        return mcc_config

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
