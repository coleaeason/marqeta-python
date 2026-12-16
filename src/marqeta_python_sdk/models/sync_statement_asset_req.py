from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SyncStatementAssetReq")


@_attrs_define
class SyncStatementAssetReq:
    """
    Attributes:
        asset_token (UUID): Unique identifier of the statement asset in Credit File Template.
        short_code (str): Unique identifier of the program.
    """

    asset_token: UUID
    short_code: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset_token = str(self.asset_token)

        short_code = self.short_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "asset_token": asset_token,
                "short_code": short_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_token = UUID(d.pop("asset_token"))

        short_code = d.pop("short_code")

        sync_statement_asset_req = cls(
            asset_token=asset_token,
            short_code=short_code,
        )

        sync_statement_asset_req.additional_properties = d
        return sync_statement_asset_req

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
