from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.product_min_payment_percentage import ProductMinPaymentPercentage


T = TypeVar("T", bound="ProductMinPaymentCalculation")


@_attrs_define
class ProductMinPaymentCalculation:
    """Contains information used to calculate the minimum payment amount.

    Attributes:
        include_past_due_amount (bool): Whether to include the past due amount when calculating the minimum payment.
        min_payment_flat_amount (float): Minimum payment, expressed as a flat amount, due on the payment due day.
        min_payment_percentage (ProductMinPaymentPercentage): Contains information used to calculate the minimum payment
            percentage.
    """

    include_past_due_amount: bool
    min_payment_flat_amount: float
    min_payment_percentage: ProductMinPaymentPercentage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        include_past_due_amount = self.include_past_due_amount

        min_payment_flat_amount = self.min_payment_flat_amount

        min_payment_percentage = self.min_payment_percentage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "include_past_due_amount": include_past_due_amount,
                "min_payment_flat_amount": min_payment_flat_amount,
                "min_payment_percentage": min_payment_percentage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_min_payment_percentage import ProductMinPaymentPercentage

        d = dict(src_dict)
        include_past_due_amount = d.pop("include_past_due_amount")

        min_payment_flat_amount = d.pop("min_payment_flat_amount")

        min_payment_percentage = ProductMinPaymentPercentage.from_dict(d.pop("min_payment_percentage"))

        product_min_payment_calculation = cls(
            include_past_due_amount=include_past_due_amount,
            min_payment_flat_amount=min_payment_flat_amount,
            min_payment_percentage=min_payment_percentage,
        )

        product_min_payment_calculation.additional_properties = d
        return product_min_payment_calculation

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
