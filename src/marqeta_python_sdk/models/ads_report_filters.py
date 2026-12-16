from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_report_filters_alias_statuses_item import AdsReportFiltersAliasStatusesItem
from ..models.ads_report_filters_alias_type import AdsReportFiltersAliasType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AdsReportFilters")


@_attrs_define
class AdsReportFilters:
    """Filters for the report.

    Attributes:
        alias_statuses (list[AdsReportFiltersAliasStatusesItem]):
        alias_type (AdsReportFiltersAliasType): Type of Visa Alias in the Alias Directory Service (ADS) profile.
            Visa supports phone and email as Visa Alias types that can be used in place of sensitive payment credentials
            details.
        end_date (str): Date when the report ends in ISO UTC format YYYY-MM-DDThh:mm:ss.000Z
        start_date (str): Date when the report starts in ISO UTC format YYYY-MM-DDThh:mm:ss.000Z
        billing_event_types (list[str] | Unset):
    """

    alias_statuses: list[AdsReportFiltersAliasStatusesItem]
    alias_type: AdsReportFiltersAliasType
    end_date: str
    start_date: str
    billing_event_types: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias_statuses = []
        for alias_statuses_item_data in self.alias_statuses:
            alias_statuses_item = alias_statuses_item_data.value
            alias_statuses.append(alias_statuses_item)

        alias_type = self.alias_type.value

        end_date = self.end_date

        start_date = self.start_date

        billing_event_types: list[str] | Unset = UNSET
        if not isinstance(self.billing_event_types, Unset):
            billing_event_types = self.billing_event_types

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aliasStatuses": alias_statuses,
                "aliasType": alias_type,
                "endDate": end_date,
                "startDate": start_date,
            }
        )
        if billing_event_types is not UNSET:
            field_dict["billingEventTypes"] = billing_event_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alias_statuses = []
        _alias_statuses = d.pop("aliasStatuses")
        for alias_statuses_item_data in _alias_statuses:
            alias_statuses_item = AdsReportFiltersAliasStatusesItem(alias_statuses_item_data)

            alias_statuses.append(alias_statuses_item)

        alias_type = AdsReportFiltersAliasType(d.pop("aliasType"))

        end_date = d.pop("endDate")

        start_date = d.pop("startDate")

        billing_event_types = cast(list[str], d.pop("billingEventTypes", UNSET))

        ads_report_filters = cls(
            alias_statuses=alias_statuses,
            alias_type=alias_type,
            end_date=end_date,
            start_date=start_date,
            billing_event_types=billing_event_types,
        )

        ads_report_filters.additional_properties = d
        return ads_report_filters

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
