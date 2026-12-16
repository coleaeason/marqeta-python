from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FleetDataPromptData")


@_attrs_define
class FleetDataPromptData:
    """If card product is configured for prompting, contains prompt data entered at the point of sale.

    Attributes:
        driver_number (str | Unset): Driver number entered at the point of sale.
        odometer (str | Unset): Fleet vehicle odometer reading entered at the point of sale.
        vehicle_number (str | Unset): Vehicle number entered at the point of sale.
    """

    driver_number: str | Unset = UNSET
    odometer: str | Unset = UNSET
    vehicle_number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        driver_number = self.driver_number

        odometer = self.odometer

        vehicle_number = self.vehicle_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if driver_number is not UNSET:
            field_dict["driver_number"] = driver_number
        if odometer is not UNSET:
            field_dict["odometer"] = odometer
        if vehicle_number is not UNSET:
            field_dict["vehicle_number"] = vehicle_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        driver_number = d.pop("driver_number", UNSET)

        odometer = d.pop("odometer", UNSET)

        vehicle_number = d.pop("vehicle_number", UNSET)

        fleet_data_prompt_data = cls(
            driver_number=driver_number,
            odometer=odometer,
            vehicle_number=vehicle_number,
        )

        fleet_data_prompt_data.additional_properties = d
        return fleet_data_prompt_data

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
