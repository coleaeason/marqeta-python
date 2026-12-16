from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.simulation_response_model_raw_iso_8583_additional_property import (
        SimulationResponseModelRawIso8583AdditionalProperty,
    )


T = TypeVar("T", bound="SimulationResponseModelRawIso8583")


@_attrs_define
class SimulationResponseModelRawIso8583:
    """ """

    additional_properties: dict[str, SimulationResponseModelRawIso8583AdditionalProperty] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulation_response_model_raw_iso_8583_additional_property import (
            SimulationResponseModelRawIso8583AdditionalProperty,
        )

        d = dict(src_dict)
        simulation_response_model_raw_iso_8583 = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = SimulationResponseModelRawIso8583AdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        simulation_response_model_raw_iso_8583.additional_properties = additional_properties
        return simulation_response_model_raw_iso_8583

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> SimulationResponseModelRawIso8583AdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: SimulationResponseModelRawIso8583AdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
