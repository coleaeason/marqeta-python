from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bin_pool_create_request_pool_type import BinPoolCreateRequestPoolType
from ..models.bin_pool_create_request_usage_type import BinPoolCreateRequestUsageType
from ..types import UNSET, Unset

T = TypeVar("T", bound="BinPoolCreateRequest")


@_attrs_define
class BinPoolCreateRequest:
    r"""Request to create a new BIN pool

    Attributes:
        name (str): Name of the BIN pool Example: Standard Visa Pool.
        token (str): Unique token for the BIN pool Example: standard-visa-pool-01.
        bin_prefixes (list[str] | Unset): List of BIN prefixes to add to the pool
        config (str | Unset): JSON configuration object Example: {\"reserved_capacity\": 10, \"min_available_bins\": 2}.
        description (str | Unset): Description of the BIN pool Example: Primary pool for standard Visa cards.
        pool_type (BinPoolCreateRequestPoolType | Unset): Type of pool Example: STANDARD.
        usage_type (BinPoolCreateRequestUsageType | Unset): BIN selection strategy Example: LEAST_EXHAUSTED.
    """

    name: str
    token: str
    bin_prefixes: list[str] | Unset = UNSET
    config: str | Unset = UNSET
    description: str | Unset = UNSET
    pool_type: BinPoolCreateRequestPoolType | Unset = UNSET
    usage_type: BinPoolCreateRequestUsageType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        token = self.token

        bin_prefixes: list[str] | Unset = UNSET
        if not isinstance(self.bin_prefixes, Unset):
            bin_prefixes = self.bin_prefixes

        config = self.config

        description = self.description

        pool_type: str | Unset = UNSET
        if not isinstance(self.pool_type, Unset):
            pool_type = self.pool_type.value

        usage_type: str | Unset = UNSET
        if not isinstance(self.usage_type, Unset):
            usage_type = self.usage_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "token": token,
            }
        )
        if bin_prefixes is not UNSET:
            field_dict["bin_prefixes"] = bin_prefixes
        if config is not UNSET:
            field_dict["config"] = config
        if description is not UNSET:
            field_dict["description"] = description
        if pool_type is not UNSET:
            field_dict["pool_type"] = pool_type
        if usage_type is not UNSET:
            field_dict["usage_type"] = usage_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        token = d.pop("token")

        bin_prefixes = cast(list[str], d.pop("bin_prefixes", UNSET))

        config = d.pop("config", UNSET)

        description = d.pop("description", UNSET)

        _pool_type = d.pop("pool_type", UNSET)
        pool_type: BinPoolCreateRequestPoolType | Unset
        if isinstance(_pool_type, Unset):
            pool_type = UNSET
        else:
            pool_type = BinPoolCreateRequestPoolType(_pool_type)

        _usage_type = d.pop("usage_type", UNSET)
        usage_type: BinPoolCreateRequestUsageType | Unset
        if isinstance(_usage_type, Unset):
            usage_type = UNSET
        else:
            usage_type = BinPoolCreateRequestUsageType(_usage_type)

        bin_pool_create_request = cls(
            name=name,
            token=token,
            bin_prefixes=bin_prefixes,
            config=config,
            description=description,
            pool_type=pool_type,
            usage_type=usage_type,
        )

        bin_pool_create_request.additional_properties = d
        return bin_pool_create_request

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
