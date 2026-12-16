from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JitFundingProgramgatewayFundingSource")


@_attrs_define
class JitFundingProgramgatewayFundingSource:
    """
    Attributes:
        always_fund (bool | Unset):  Default: False.
        enabled (bool | Unset):  Default: False.
        funding_source_token (str | Unset): Required if enabled
        refunds_destination (str | Unset): Valid values: GATEWAY, GPA, WATERFALL
    """

    always_fund: bool | Unset = False
    enabled: bool | Unset = False
    funding_source_token: str | Unset = UNSET
    refunds_destination: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        always_fund = self.always_fund

        enabled = self.enabled

        funding_source_token = self.funding_source_token

        refunds_destination = self.refunds_destination

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if always_fund is not UNSET:
            field_dict["always_fund"] = always_fund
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
        always_fund = d.pop("always_fund", UNSET)

        enabled = d.pop("enabled", UNSET)

        funding_source_token = d.pop("funding_source_token", UNSET)

        refunds_destination = d.pop("refunds_destination", UNSET)

        jit_funding_programgateway_funding_source = cls(
            always_fund=always_fund,
            enabled=enabled,
            funding_source_token=funding_source_token,
            refunds_destination=refunds_destination,
        )

        jit_funding_programgateway_funding_source.additional_properties = d
        return jit_funding_programgateway_funding_source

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
