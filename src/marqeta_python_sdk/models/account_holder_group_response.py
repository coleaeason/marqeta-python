from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_holder_group_config import AccountHolderGroupConfig


T = TypeVar("T", bound="AccountHolderGroupResponse")


@_attrs_define
class AccountHolderGroupResponse:
    """
    Attributes:
        config (AccountHolderGroupConfig | Unset):
        name (str | Unset): 40 char max
        token (str | Unset): 36 char max
    """

    config: AccountHolderGroupConfig | Unset = UNSET
    name: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        name = self.name

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if config is not UNSET:
            field_dict["config"] = config
        if name is not UNSET:
            field_dict["name"] = name
        if token is not UNSET:
            field_dict["token"] = token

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

        token = d.pop("token", UNSET)

        account_holder_group_response = cls(
            config=config,
            name=name,
            token=token,
        )

        account_holder_group_response.additional_properties = d
        return account_holder_group_response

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
