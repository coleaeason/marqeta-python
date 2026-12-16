from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.interest_calculation_day_count import InterestCalculationDayCount
from ..models.interest_calculation_exclude_tran_types_item import InterestCalculationExcludeTranTypesItem
from ..models.interest_calculation_grace_days_application import InterestCalculationGraceDaysApplication
from ..models.interest_calculation_interest_application_item import InterestCalculationInterestApplicationItem
from ..models.interest_calculation_method import InterestCalculationMethod
from ..models.interest_on_grace_reactivation_enum import InterestOnGraceReactivationEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="InterestCalculation")


@_attrs_define
class InterestCalculation:
    """Contains the configurations for interest calculation.

    Attributes:
        day_count (InterestCalculationDayCount): Day-count convention.
        grace_days_application (InterestCalculationGraceDaysApplication): Determines the last day of grace period based
            on which interest charges are calculated.
        interest_application (list[InterestCalculationInterestApplicationItem]): One or more balance types on which
            interest is applied.
        interest_on_grace_reactivation (InterestOnGraceReactivationEnum): Determines whether to charge or waive interest
            for the billing period when the balance is paid off.
        method (InterestCalculationMethod): Method of interest calculation.
        minimum_interest (float): When interest is applied, this value determines the minimum amount of interest that
            can be charged.
        exclude_tran_types (list[InterestCalculationExcludeTranTypesItem] | Unset): One or more transactions that are
            excluded from current billing period's interest charge, but included in next.
    """

    day_count: InterestCalculationDayCount
    grace_days_application: InterestCalculationGraceDaysApplication
    interest_application: list[InterestCalculationInterestApplicationItem]
    interest_on_grace_reactivation: InterestOnGraceReactivationEnum
    method: InterestCalculationMethod
    minimum_interest: float
    exclude_tran_types: list[InterestCalculationExcludeTranTypesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        day_count = self.day_count.value

        grace_days_application = self.grace_days_application.value

        interest_application = []
        for interest_application_item_data in self.interest_application:
            interest_application_item = interest_application_item_data.value
            interest_application.append(interest_application_item)

        interest_on_grace_reactivation = self.interest_on_grace_reactivation.value

        method = self.method.value

        minimum_interest = self.minimum_interest

        exclude_tran_types: list[str] | Unset = UNSET
        if not isinstance(self.exclude_tran_types, Unset):
            exclude_tran_types = []
            for exclude_tran_types_item_data in self.exclude_tran_types:
                exclude_tran_types_item = exclude_tran_types_item_data.value
                exclude_tran_types.append(exclude_tran_types_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "day_count": day_count,
                "grace_days_application": grace_days_application,
                "interest_application": interest_application,
                "interest_on_grace_reactivation": interest_on_grace_reactivation,
                "method": method,
                "minimum_interest": minimum_interest,
            }
        )
        if exclude_tran_types is not UNSET:
            field_dict["exclude_tran_types"] = exclude_tran_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day_count = InterestCalculationDayCount(d.pop("day_count"))

        grace_days_application = InterestCalculationGraceDaysApplication(d.pop("grace_days_application"))

        interest_application = []
        _interest_application = d.pop("interest_application")
        for interest_application_item_data in _interest_application:
            interest_application_item = InterestCalculationInterestApplicationItem(interest_application_item_data)

            interest_application.append(interest_application_item)

        interest_on_grace_reactivation = InterestOnGraceReactivationEnum(d.pop("interest_on_grace_reactivation"))

        method = InterestCalculationMethod(d.pop("method"))

        minimum_interest = d.pop("minimum_interest")

        _exclude_tran_types = d.pop("exclude_tran_types", UNSET)
        exclude_tran_types: list[InterestCalculationExcludeTranTypesItem] | Unset = UNSET
        if _exclude_tran_types is not UNSET:
            exclude_tran_types = []
            for exclude_tran_types_item_data in _exclude_tran_types:
                exclude_tran_types_item = InterestCalculationExcludeTranTypesItem(exclude_tran_types_item_data)

                exclude_tran_types.append(exclude_tran_types_item)

        interest_calculation = cls(
            day_count=day_count,
            grace_days_application=grace_days_application,
            interest_application=interest_application,
            interest_on_grace_reactivation=interest_on_grace_reactivation,
            method=method,
            minimum_interest=minimum_interest,
            exclude_tran_types=exclude_tran_types,
        )

        interest_calculation.additional_properties = d
        return interest_calculation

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
