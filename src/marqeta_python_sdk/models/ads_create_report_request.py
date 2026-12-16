from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_create_report_request_report_type import AdsCreateReportRequestReportType

if TYPE_CHECKING:
    from ..models.ads_report_filters import AdsReportFilters


T = TypeVar("T", bound="AdsCreateReportRequest")


@_attrs_define
class AdsCreateReportRequest:
    """ADS create report request.

    Attributes:
        filters (AdsReportFilters): Filters for the report.
        format_ (str): The format of the report
        report_type (AdsCreateReportRequestReportType): Indicates the type of report.
    """

    filters: AdsReportFilters
    format_: str
    report_type: AdsCreateReportRequestReportType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filters = self.filters.to_dict()

        format_ = self.format_

        report_type = self.report_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filters": filters,
                "format": format_,
                "reportType": report_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_report_filters import AdsReportFilters

        d = dict(src_dict)
        filters = AdsReportFilters.from_dict(d.pop("filters"))

        format_ = d.pop("format")

        report_type = AdsCreateReportRequestReportType(d.pop("reportType"))

        ads_create_report_request = cls(
            filters=filters,
            format_=format_,
            report_type=report_type,
        )

        ads_create_report_request.additional_properties = d
        return ads_create_report_request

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
