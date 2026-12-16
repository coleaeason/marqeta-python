from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tag import Tag


T = TypeVar("T", bound="TriggeredRule")


@_attrs_define
class TriggeredRule:
    """Provides a list of rules triggered by a fraud event, along with the information on tags and rule characteristics.

    Attributes:
        alert (bool | Unset): Indicates if the rule triggered an alert.
        entity_type (str | Unset): The entity type where the triggered rule was defined.
        rule_name (str | Unset): Name of the rule, as defined in the Real-Time Decisioning dashboard that was triggered.
        suppress_alert (bool | Unset): Indicates if the triggered rule has `suppress_alert` in the definition.
        tags (list[Tag] | Unset): All the tags defined in the triggered rule.
    """

    alert: bool | Unset = UNSET
    entity_type: str | Unset = UNSET
    rule_name: str | Unset = UNSET
    suppress_alert: bool | Unset = UNSET
    tags: list[Tag] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert = self.alert

        entity_type = self.entity_type

        rule_name = self.rule_name

        suppress_alert = self.suppress_alert

        tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.to_dict()
                tags.append(tags_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alert is not UNSET:
            field_dict["alert"] = alert
        if entity_type is not UNSET:
            field_dict["entity_type"] = entity_type
        if rule_name is not UNSET:
            field_dict["rule_name"] = rule_name
        if suppress_alert is not UNSET:
            field_dict["suppress_alert"] = suppress_alert
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tag import Tag

        d = dict(src_dict)
        alert = d.pop("alert", UNSET)

        entity_type = d.pop("entity_type", UNSET)

        rule_name = d.pop("rule_name", UNSET)

        suppress_alert = d.pop("suppress_alert", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: list[Tag] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = Tag.from_dict(tags_item_data)

                tags.append(tags_item)

        triggered_rule = cls(
            alert=alert,
            entity_type=entity_type,
            rule_name=rule_name,
            suppress_alert=suppress_alert,
            tags=tags,
        )

        triggered_rule.additional_properties = d
        return triggered_rule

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
