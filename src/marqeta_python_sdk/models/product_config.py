from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_config_billing_cycle_day_strategy import ProductConfigBillingCycleDayStrategy
from ..models.product_config_billing_cycle_frequency import ProductConfigBillingCycleFrequency
from ..models.product_fee_type import ProductFeeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_config_product_config_periodic_fees import ProductConfigProductConfigPeriodicFees


T = TypeVar("T", bound="ProductConfig")


@_attrs_define
class ProductConfig:
    """Contains information on configurations for billing cycle day, payment due day, and fees.

    Attributes:
        billing_cycle_day (int): Day of the month when the billing cycle starts.
        billing_cycle_day_strategy (ProductConfigBillingCycleDayStrategy | Unset): Determines if the billing cycle day
            is manually set or determined dynamically during account creation based on cycling logic. Default:
            ProductConfigBillingCycleDayStrategy.MANUAL.
        billing_cycle_frequency (ProductConfigBillingCycleFrequency | Unset): Frequency at which the account is billed.
            Default: ProductConfigBillingCycleFrequency.MONTHLY.
        fees (list[ProductFeeType] | Unset): One or more fee types.
        payment_due_day (int | Unset): Day of month the payment for the previous billing cycle is due.

            This field is deprecated.
            Use the `product.payment_due_interval` field instead.
            To retrieve `payment_due_interval`, see <</core-api/credit-products#retrieveProduct, Retrieve credit product,
            config.payment_due_interval>>.
        payment_due_interval (int | Unset): Specifies the payment due interval that is used to determine the payment due
            date for a billing cycle.
            A value of -1 indicates one day prior to the next billing cycle date.

            For consumer programs, a minimum gap of 21 days is required between when a statement is delivered and the
            payment due date. Default: -1.
        periodic_fees (list[ProductConfigProductConfigPeriodicFees] | Unset): Contains one or more periodic fees.
    """

    billing_cycle_day: int
    billing_cycle_day_strategy: ProductConfigBillingCycleDayStrategy | Unset = (
        ProductConfigBillingCycleDayStrategy.MANUAL
    )
    billing_cycle_frequency: ProductConfigBillingCycleFrequency | Unset = ProductConfigBillingCycleFrequency.MONTHLY
    fees: list[ProductFeeType] | Unset = UNSET
    payment_due_day: int | Unset = UNSET
    payment_due_interval: int | Unset = -1
    periodic_fees: list[ProductConfigProductConfigPeriodicFees] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_cycle_day = self.billing_cycle_day

        billing_cycle_day_strategy: str | Unset = UNSET
        if not isinstance(self.billing_cycle_day_strategy, Unset):
            billing_cycle_day_strategy = self.billing_cycle_day_strategy.value

        billing_cycle_frequency: str | Unset = UNSET
        if not isinstance(self.billing_cycle_frequency, Unset):
            billing_cycle_frequency = self.billing_cycle_frequency.value

        fees: list[str] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.value
                fees.append(fees_item)

        payment_due_day = self.payment_due_day

        payment_due_interval = self.payment_due_interval

        periodic_fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.periodic_fees, Unset):
            periodic_fees = []
            for periodic_fees_item_data in self.periodic_fees:
                periodic_fees_item = periodic_fees_item_data.to_dict()
                periodic_fees.append(periodic_fees_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "billing_cycle_day": billing_cycle_day,
            }
        )
        if billing_cycle_day_strategy is not UNSET:
            field_dict["billing_cycle_day_strategy"] = billing_cycle_day_strategy
        if billing_cycle_frequency is not UNSET:
            field_dict["billing_cycle_frequency"] = billing_cycle_frequency
        if fees is not UNSET:
            field_dict["fees"] = fees
        if payment_due_day is not UNSET:
            field_dict["payment_due_day"] = payment_due_day
        if payment_due_interval is not UNSET:
            field_dict["payment_due_interval"] = payment_due_interval
        if periodic_fees is not UNSET:
            field_dict["periodic_fees"] = periodic_fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_config_product_config_periodic_fees import ProductConfigProductConfigPeriodicFees

        d = dict(src_dict)
        billing_cycle_day = d.pop("billing_cycle_day")

        _billing_cycle_day_strategy = d.pop("billing_cycle_day_strategy", UNSET)
        billing_cycle_day_strategy: ProductConfigBillingCycleDayStrategy | Unset
        if isinstance(_billing_cycle_day_strategy, Unset):
            billing_cycle_day_strategy = UNSET
        else:
            billing_cycle_day_strategy = ProductConfigBillingCycleDayStrategy(_billing_cycle_day_strategy)

        _billing_cycle_frequency = d.pop("billing_cycle_frequency", UNSET)
        billing_cycle_frequency: ProductConfigBillingCycleFrequency | Unset
        if isinstance(_billing_cycle_frequency, Unset):
            billing_cycle_frequency = UNSET
        else:
            billing_cycle_frequency = ProductConfigBillingCycleFrequency(_billing_cycle_frequency)

        _fees = d.pop("fees", UNSET)
        fees: list[ProductFeeType] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = ProductFeeType(fees_item_data)

                fees.append(fees_item)

        payment_due_day = d.pop("payment_due_day", UNSET)

        payment_due_interval = d.pop("payment_due_interval", UNSET)

        _periodic_fees = d.pop("periodic_fees", UNSET)
        periodic_fees: list[ProductConfigProductConfigPeriodicFees] | Unset = UNSET
        if _periodic_fees is not UNSET:
            periodic_fees = []
            for periodic_fees_item_data in _periodic_fees:
                periodic_fees_item = ProductConfigProductConfigPeriodicFees.from_dict(periodic_fees_item_data)

                periodic_fees.append(periodic_fees_item)

        product_config = cls(
            billing_cycle_day=billing_cycle_day,
            billing_cycle_day_strategy=billing_cycle_day_strategy,
            billing_cycle_frequency=billing_cycle_frequency,
            fees=fees,
            payment_due_day=payment_due_day,
            payment_due_interval=payment_due_interval,
            periodic_fees=periodic_fees,
        )

        product_config.additional_properties = d
        return product_config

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
