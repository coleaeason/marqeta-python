from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JitFundingProgramFundingSource")


@_attrs_define
class JitFundingProgramFundingSource:
    """
    Attributes:
        enabled (bool | Unset):  Default: False.
        funding_source_token (str | Unset): required if enabled
        refunds_destination (str | Unset): Valid values: PROGRAM_FUNDING_SOURCE, GPA, WATERFALL
    """

    enabled: bool | Unset = False
    funding_source_token: str | Unset = UNSET
    refunds_destination: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        funding_source_token = self.funding_source_token

        refunds_destination = self.refunds_destination

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if funding_source_token is not UNSET:
            field_dict["funding_source_token"] = funding_source_token
        if refunds_destination is not UNSET:
            field_dict["refunds_destination"] = refunds_destination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        funding_source_token = d.pop("funding_source_token", UNSET)

        refunds_destination = d.pop("refunds_destination", UNSET)

        jit_funding_program_funding_source = cls(
            enabled=enabled,
            funding_source_token=funding_source_token,
            refunds_destination=refunds_destination,
        )

        jit_funding_program_funding_source.additional_properties = d
        return jit_funding_program_funding_source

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
