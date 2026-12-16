from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_alias_inquiry_details import AdsAliasInquiryDetails
    from ..models.ads_alias_inquiry_summary import AdsAliasInquirySummary


T = TypeVar("T", bound="AdsAliasInquiryResponse")


@_attrs_define
class AdsAliasInquiryResponse:
    """Response object containing Visa Aliases available for alias resolution.
    One or more Visa Aliases maybe available.

        Attributes:
            summary (AdsAliasInquirySummary): Summary of available Visa Aliases.
            details (list[AdsAliasInquiryDetails] | Unset): Information associated with available Visa Aliases.
    """

    summary: AdsAliasInquirySummary
    details: list[AdsAliasInquiryDetails] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        summary = self.summary.to_dict()

        details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = []
            for details_item_data in self.details:
                details_item = details_item_data.to_dict()
                details.append(details_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "summary": summary,
            }
        )
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_alias_inquiry_details import AdsAliasInquiryDetails
        from ..models.ads_alias_inquiry_summary import AdsAliasInquirySummary

        d = dict(src_dict)
        summary = AdsAliasInquirySummary.from_dict(d.pop("summary"))

        _details = d.pop("details", UNSET)
        details: list[AdsAliasInquiryDetails] | Unset = UNSET
        if _details is not UNSET:
            details = []
            for details_item_data in _details:
                details_item = AdsAliasInquiryDetails.from_dict(details_item_data)

                details.append(details_item)

        ads_alias_inquiry_response = cls(
            summary=summary,
            details=details,
        )

        ads_alias_inquiry_response.additional_properties = d
        return ads_alias_inquiry_response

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
