from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RiskcontrolTags")


@_attrs_define
class RiskcontrolTags:
    """The RiskControl tags that were triggered by the transaction.

    Attributes:
        rule_name (str | Unset): Name of the rule, as defined in the Real-Time Decisioning dashboard, that was
            triggered.
        tag (str | Unset): Tag name defined in the rule definition in the Real-Time Decisioning dashboard.
        values (list[str] | Unset): Value associated with the tag.
    """

    rule_name: str | Unset = UNSET
    tag: str | Unset = UNSET
    values: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rule_name = self.rule_name

        tag = self.tag

        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rule_name is not UNSET:
            field_dict["rule_name"] = rule_name
        if tag is not UNSET:
            field_dict["tag"] = tag
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rule_name = d.pop("rule_name", UNSET)

        tag = d.pop("tag", UNSET)

        values = cast(list[str], d.pop("values", UNSET))

        riskcontrol_tags = cls(
            rule_name=rule_name,
            tag=tag,
            values=values,
        )

        riskcontrol_tags.additional_properties = d
        return riskcontrol_tags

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
