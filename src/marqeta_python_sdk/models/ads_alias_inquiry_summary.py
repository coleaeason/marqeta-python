from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdsAliasInquirySummary")


@_attrs_define
class AdsAliasInquirySummary:
    """Summary of available Visa Aliases.

    Attributes:
        aliases_found (int): Number of available Visa Aliases found.
        aliases_not_found (int): Number of Visa Aliases not found.
        aliases_repeated (int): Number of duplicate Visa Aliases.
        aliases_total (int): Total number of available Visa Aliases.
    """

    aliases_found: int
    aliases_not_found: int
    aliases_repeated: int
    aliases_total: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aliases_found = self.aliases_found

        aliases_not_found = self.aliases_not_found

        aliases_repeated = self.aliases_repeated

        aliases_total = self.aliases_total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aliasesFound": aliases_found,
                "aliasesNotFound": aliases_not_found,
                "aliasesRepeated": aliases_repeated,
                "aliasesTotal": aliases_total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aliases_found = d.pop("aliasesFound")

        aliases_not_found = d.pop("aliasesNotFound")

        aliases_repeated = d.pop("aliasesRepeated")

        aliases_total = d.pop("aliasesTotal")

        ads_alias_inquiry_summary = cls(
            aliases_found=aliases_found,
            aliases_not_found=aliases_not_found,
            aliases_repeated=aliases_repeated,
            aliases_total=aliases_total,
        )

        ads_alias_inquiry_summary.additional_properties = d
        return ads_alias_inquiry_summary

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
