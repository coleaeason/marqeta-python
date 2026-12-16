from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_holder_group_config import AccountHolderGroupConfig


T = TypeVar("T", bound="AccountHolderGroupUpdateRequest")


@_attrs_define
class AccountHolderGroupUpdateRequest:
    """
    Attributes:
        config (AccountHolderGroupConfig | Unset):
        name (str | Unset):
    """

    config: AccountHolderGroupConfig | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if config is not UNSET:
            field_dict["config"] = config
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_holder_group_config import AccountHolderGroupConfig

        d = dict(src_dict)
        _config = d.pop("config", UNSET)
        config: AccountHolderGroupConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = AccountHolderGroupConfig.from_dict(_config)

        name = d.pop("name", UNSET)

        account_holder_group_update_request = cls(
            config=config,
            name=name,
        )

        account_holder_group_update_request.additional_properties = d
        return account_holder_group_update_request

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
