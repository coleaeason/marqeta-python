from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JitFundingPaymentcardFundingSource")


@_attrs_define
class JitFundingPaymentcardFundingSource:
    """
    Attributes:
        enabled (bool | Unset):  Default: False.
        refunds_destination (str | Unset): Valid values: GATEWAY, GPA, WATERFALL
    """

    enabled: bool | Unset = False
    refunds_destination: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        refunds_destination = self.refunds_destination

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if refunds_destination is not UNSET:
            field_dict["refunds_destination"] = refunds_destination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        refunds_destination = d.pop("refunds_destination", UNSET)

        jit_funding_paymentcard_funding_source = cls(
            enabled=enabled,
            refunds_destination=refunds_destination,
        )

        jit_funding_paymentcard_funding_source.additional_properties = d
        return jit_funding_paymentcard_funding_source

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
