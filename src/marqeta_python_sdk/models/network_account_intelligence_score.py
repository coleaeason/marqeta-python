from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkAccountIntelligenceScore")


@_attrs_define
class NetworkAccountIntelligenceScore:
    """Account intelligence score information, as provided by the Mastercard network.

    Attributes:
        name (str | Unset): The name, as provided by the Mastercard network.
        service_type (str | Unset): The service type, as provided by the Mastercard network.
        value (str | Unset): The value, as provided by the Mastercard network.
    """

    name: str | Unset = UNSET
    service_type: str | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        service_type = self.service_type

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if service_type is not UNSET:
            field_dict["service_type"] = service_type
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        service_type = d.pop("service_type", UNSET)

        value = d.pop("value", UNSET)

        network_account_intelligence_score = cls(
            name=name,
            service_type=service_type,
            value=value,
        )

        network_account_intelligence_score.additional_properties = d
        return network_account_intelligence_score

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
