from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Msa")


@_attrs_define
class Msa:
    """
    Attributes:
        campaign_token (str):
        reload_amount (float):
        trigger_amount (float):
    """

    campaign_token: str
    reload_amount: float
    trigger_amount: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campaign_token = self.campaign_token

        reload_amount = self.reload_amount

        trigger_amount = self.trigger_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "campaign_token": campaign_token,
                "reload_amount": reload_amount,
                "trigger_amount": trigger_amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        campaign_token = d.pop("campaign_token")

        reload_amount = d.pop("reload_amount")

        trigger_amount = d.pop("trigger_amount")

        msa = cls(
            campaign_token=campaign_token,
            reload_amount=reload_amount,
            trigger_amount=trigger_amount,
        )

        msa.additional_properties = d
        return msa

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
