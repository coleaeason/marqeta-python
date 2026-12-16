from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTCAddress")


@_attrs_define
class PTCAddress:
    """
    Attributes:
        city (str):
        county (str):
        line1 (str):
        postal_code (str):
        state (str):
        country (str | Unset):
        line2 (str | Unset):
    """

    city: str
    county: str
    line1: str
    postal_code: str
    state: str
    country: str | Unset = UNSET
    line2: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        city = self.city

        county = self.county

        line1 = self.line1

        postal_code = self.postal_code

        state = self.state

        country = self.country

        line2 = self.line2

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "city": city,
                "county": county,
                "line1": line1,
                "postal_code": postal_code,
                "state": state,
            }
        )
        if country is not UNSET:
            field_dict["country"] = country
        if line2 is not UNSET:
            field_dict["line2"] = line2

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        city = d.pop("city")

        county = d.pop("county")

        line1 = d.pop("line1")

        postal_code = d.pop("postal_code")

        state = d.pop("state")

        country = d.pop("country", UNSET)

        line2 = d.pop("line2", UNSET)

        ptc_address = cls(
            city=city,
            county=county,
            line1=line1,
            postal_code=postal_code,
            state=state,
            country=country,
            line2=line2,
        )

        ptc_address.additional_properties = d
        return ptc_address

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
