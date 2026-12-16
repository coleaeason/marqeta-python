from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Airline")


@_attrs_define
class Airline:
    """Contains information about airline-related transactions.

    Attributes:
        depart_date (datetime.datetime | Unset): The date and time of departure.
        origination_city (str | Unset): The city where the flight originates.
        passenger_name (str | Unset): The name of the passenger.
    """

    depart_date: datetime.datetime | Unset = UNSET
    origination_city: str | Unset = UNSET
    passenger_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        depart_date: str | Unset = UNSET
        if not isinstance(self.depart_date, Unset):
            depart_date = self.depart_date.isoformat()

        origination_city = self.origination_city

        passenger_name = self.passenger_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if depart_date is not UNSET:
            field_dict["depart_date"] = depart_date
        if origination_city is not UNSET:
            field_dict["origination_city"] = origination_city
        if passenger_name is not UNSET:
            field_dict["passenger_name"] = passenger_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _depart_date = d.pop("depart_date", UNSET)
        depart_date: datetime.datetime | Unset
        if isinstance(_depart_date, Unset):
            depart_date = UNSET
        else:
            depart_date = datetime.datetime.fromisoformat(_depart_date)

        origination_city = d.pop("origination_city", UNSET)

        passenger_name = d.pop("passenger_name", UNSET)

        airline = cls(
            depart_date=depart_date,
            origination_city=origination_city,
            passenger_name=passenger_name,
        )

        airline.additional_properties = d
        return airline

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
