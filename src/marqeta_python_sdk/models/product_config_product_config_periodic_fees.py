from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_config_product_config_periodic_fees_frequency import (
    ProductConfigProductConfigPeriodicFeesFrequency,
)

T = TypeVar("T", bound="ProductConfigProductConfigPeriodicFees")


@_attrs_define
class ProductConfigProductConfigPeriodicFees:
    """Contains information on a periodic fee.

    Attributes:
        frequency (ProductConfigProductConfigPeriodicFeesFrequency): How frequently the fee is charged.
        number_of_days_post_activation (int): Number of days after an account is activated that the initial fee is
            charged.
            For example, if the value in this field is `30`, then the initial fee is charged 30 days after an account is
            activated.
    """

    frequency: ProductConfigProductConfigPeriodicFeesFrequency
    number_of_days_post_activation: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        frequency = self.frequency.value

        number_of_days_post_activation = self.number_of_days_post_activation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "frequency": frequency,
                "number_of_days_post_activation": number_of_days_post_activation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        frequency = ProductConfigProductConfigPeriodicFeesFrequency(d.pop("frequency"))

        number_of_days_post_activation = d.pop("number_of_days_post_activation")

        product_config_product_config_periodic_fees = cls(
            frequency=frequency,
            number_of_days_post_activation=number_of_days_post_activation,
        )

        product_config_product_config_periodic_fees.additional_properties = d
        return product_config_product_config_periodic_fees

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
