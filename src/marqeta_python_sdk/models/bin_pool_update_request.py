from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bin_pool_update_request_usage_type import BinPoolUpdateRequestUsageType
from ..types import UNSET, Unset

T = TypeVar("T", bound="BinPoolUpdateRequest")


@_attrs_define
class BinPoolUpdateRequest:
    r"""Request to update a BIN pool

    Attributes:
        active (bool | Unset): Whether the pool is active
        config (str | Unset): JSON configuration object Example: {\"reserved_capacity\": 20, \"min_available_bins\": 5}.
        description (str | Unset): Description of the BIN pool Example: Updated description.
        name (str | Unset): Name of the BIN pool Example: Updated Pool Name.
        usage_type (BinPoolUpdateRequestUsageType | Unset): BIN selection strategy Example: RANDOM.
    """

    active: bool | Unset = UNSET
    config: str | Unset = UNSET
    description: str | Unset = UNSET
    name: str | Unset = UNSET
    usage_type: BinPoolUpdateRequestUsageType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        config = self.config

        description = self.description

        name = self.name

        usage_type: str | Unset = UNSET
        if not isinstance(self.usage_type, Unset):
            usage_type = self.usage_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if config is not UNSET:
            field_dict["config"] = config
        if description is not UNSET:
            field_dict["description"] = description
        if name is not UNSET:
            field_dict["name"] = name
        if usage_type is not UNSET:
            field_dict["usage_type"] = usage_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active", UNSET)

        config = d.pop("config", UNSET)

        description = d.pop("description", UNSET)

        name = d.pop("name", UNSET)

        _usage_type = d.pop("usage_type", UNSET)
        usage_type: BinPoolUpdateRequestUsageType | Unset
        if isinstance(_usage_type, Unset):
            usage_type = UNSET
        else:
            usage_type = BinPoolUpdateRequestUsageType(_usage_type)

        bin_pool_update_request = cls(
            active=active,
            config=config,
            description=description,
            name=name,
            usage_type=usage_type,
        )

        bin_pool_update_request.additional_properties = d
        return bin_pool_update_request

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
