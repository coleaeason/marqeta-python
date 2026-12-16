from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Program")


@_attrs_define
class Program:
    """Information about the program on the Marqeta platform.

    Attributes:
        long_code (str): The program long code on the Marqeta platform.
        program_id (str): The program identifier on the Marqeta platform.
        short_code (str): The program short code on the Marqeta platform.
    """

    long_code: str
    program_id: str
    short_code: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        long_code = self.long_code

        program_id = self.program_id

        short_code = self.short_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "long_code": long_code,
                "program_id": program_id,
                "short_code": short_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        long_code = d.pop("long_code")

        program_id = d.pop("program_id")

        short_code = d.pop("short_code")

        program = cls(
            long_code=long_code,
            program_id=program_id,
            short_code=short_code,
        )

        program.additional_properties = d
        return program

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
