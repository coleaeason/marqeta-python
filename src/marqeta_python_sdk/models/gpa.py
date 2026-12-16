from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Gpa")


@_attrs_define
class Gpa:
    """Defines the type of order.

    Attributes:
        reload_amount (float): Available balance on the card after the reload has completed.

            This value must be greater than or equal to the value of `trigger_amount`.
            Note that this is not the same as the amount added to the card, which will vary from reload to reload.
        trigger_amount (float): Threshold that determines when the reload happens.

            The reload is triggered when the card balance falls below this amount.
    """

    reload_amount: float
    trigger_amount: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reload_amount = self.reload_amount

        trigger_amount = self.trigger_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reload_amount": reload_amount,
                "trigger_amount": trigger_amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reload_amount = d.pop("reload_amount")

        trigger_amount = d.pop("trigger_amount")

        gpa = cls(
            reload_amount=reload_amount,
            trigger_amount=trigger_amount,
        )

        gpa.additional_properties = d
        return gpa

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
