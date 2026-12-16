from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mcc_config import MCCConfig
    from ..models.mcc_group_model_mccs_item import MccGroupModelMccsItem


T = TypeVar("T", bound="MccGroupModel")


@_attrs_define
class MccGroupModel:
    """
    Attributes:
        mccs (list[MccGroupModelMccsItem]):
        name (str):
        active (bool | Unset):  Default: False.
        config (MCCConfig | Unset):
        token (str | Unset):
    """

    mccs: list[MccGroupModelMccsItem]
    name: str
    active: bool | Unset = False
    config: MCCConfig | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mccs = []
        for mccs_item_data in self.mccs:
            mccs_item = mccs_item_data.to_dict()
            mccs.append(mccs_item)

        name = self.name

        active = self.active

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mccs": mccs,
                "name": name,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if config is not UNSET:
            field_dict["config"] = config
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcc_config import MCCConfig
        from ..models.mcc_group_model_mccs_item import MccGroupModelMccsItem

        d = dict(src_dict)
        mccs = []
        _mccs = d.pop("mccs")
        for mccs_item_data in _mccs:
            mccs_item = MccGroupModelMccsItem.from_dict(mccs_item_data)

            mccs.append(mccs_item)

        name = d.pop("name")

        active = d.pop("active", UNSET)

        _config = d.pop("config", UNSET)
        config: MCCConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = MCCConfig.from_dict(_config)

        token = d.pop("token", UNSET)

        mcc_group_model = cls(
            mccs=mccs,
            name=name,
            active=active,
            config=config,
            token=token,
        )

        mcc_group_model.additional_properties = d
        return mcc_group_model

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
