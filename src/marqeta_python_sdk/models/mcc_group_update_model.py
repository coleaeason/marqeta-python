from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mcc_config import MCCConfig


T = TypeVar("T", bound="MccGroupUpdateModel")


@_attrs_define
class MccGroupUpdateModel:
    """
    Attributes:
        active (bool | Unset):  Default: False.
        config (MCCConfig | Unset):
        mccs (list[str] | Unset):
        name (str | Unset):
    """

    active: bool | Unset = False
    config: MCCConfig | Unset = UNSET
    mccs: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        mccs: list[str] | Unset = UNSET
        if not isinstance(self.mccs, Unset):
            mccs = self.mccs

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if config is not UNSET:
            field_dict["config"] = config
        if mccs is not UNSET:
            field_dict["mccs"] = mccs
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcc_config import MCCConfig

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        _config = d.pop("config", UNSET)
        config: MCCConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = MCCConfig.from_dict(_config)

        mccs = cast(list[str], d.pop("mccs", UNSET))

        name = d.pop("name", UNSET)

        mcc_group_update_model = cls(
            active=active,
            config=config,
            mccs=mccs,
            name=name,
        )

        mcc_group_update_model.additional_properties = d
        return mcc_group_update_model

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
