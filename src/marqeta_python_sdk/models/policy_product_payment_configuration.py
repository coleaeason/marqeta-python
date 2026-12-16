from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_allocation_order_enum import PaymentAllocationOrderEnum
from ..models.policy_product_payment_configuration_billing_cycle_day_strategy import (
    PolicyProductPaymentConfigurationBillingCycleDayStrategy,
)
from ..models.policy_product_payment_configuration_billing_cycle_frequency import (
    PolicyProductPaymentConfigurationBillingCycleFrequency,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_product_min_payment_calculation import PolicyProductMinPaymentCalculation


T = TypeVar("T", bound="PolicyProductPaymentConfiguration")


@_attrs_define
class PolicyProductPaymentConfiguration:
    """Contains the configurations for billing cycle day, payment due day, and fees.

    Attributes:
        allocation_order (list[PaymentAllocationOrderEnum]): Ordered list of balance types to which payments are
            allocated, from first to last.
        billing_cycle_day (int): Day of the month when the billing cycle starts.
        min_payment_calculation (PolicyProductMinPaymentCalculation): Contains information used to calculate the minimum
            payment amount on a credit product policy.
        billing_cycle_day_strategy (PolicyProductPaymentConfigurationBillingCycleDayStrategy | Unset): Determines if the
            billing cycle day is manually set or determined dynamically during account creation based on cycling logic.
            Default: PolicyProductPaymentConfigurationBillingCycleDayStrategy.MANUAL.
        billing_cycle_frequency (PolicyProductPaymentConfigurationBillingCycleFrequency | Unset): Frequency at which the
            account is billed. Default: PolicyProductPaymentConfigurationBillingCycleFrequency.MONTHLY.
        due_day (int | Unset): Day of month the payment for the previous billing cycle is due.

            This field is being deprecated and replaced by `payment_due_interval` of a product policy.
            To retrieve `payment_due_interval`, see <</core-api/credit-policies#retrieveProductPolicy, Retrieve credit
            product policy, payments.payment_due_interval>>.
        payment_due_interval (int | Unset): Specifies the payment due interval that is used to determine the payment due
            date for a billing cycle.
            A value of -1 indicates one day prior to the next billing cycle date.

            For consumer programs, a minimum gap of 21 days is required between when a statement is delivered and the
            payment due date. Default: -1.
    """

    allocation_order: list[PaymentAllocationOrderEnum]
    billing_cycle_day: int
    min_payment_calculation: PolicyProductMinPaymentCalculation
    billing_cycle_day_strategy: PolicyProductPaymentConfigurationBillingCycleDayStrategy | Unset = (
        PolicyProductPaymentConfigurationBillingCycleDayStrategy.MANUAL
    )
    billing_cycle_frequency: PolicyProductPaymentConfigurationBillingCycleFrequency | Unset = (
        PolicyProductPaymentConfigurationBillingCycleFrequency.MONTHLY
    )
    due_day: int | Unset = UNSET
    payment_due_interval: int | Unset = -1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allocation_order = []
        for allocation_order_item_data in self.allocation_order:
            allocation_order_item = allocation_order_item_data.value
            allocation_order.append(allocation_order_item)

        billing_cycle_day = self.billing_cycle_day

        min_payment_calculation = self.min_payment_calculation.to_dict()

        billing_cycle_day_strategy: str | Unset = UNSET
        if not isinstance(self.billing_cycle_day_strategy, Unset):
            billing_cycle_day_strategy = self.billing_cycle_day_strategy.value

        billing_cycle_frequency: str | Unset = UNSET
        if not isinstance(self.billing_cycle_frequency, Unset):
            billing_cycle_frequency = self.billing_cycle_frequency.value

        due_day = self.due_day

        payment_due_interval = self.payment_due_interval

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allocation_order": allocation_order,
                "billing_cycle_day": billing_cycle_day,
                "min_payment_calculation": min_payment_calculation,
            }
        )
        if billing_cycle_day_strategy is not UNSET:
            field_dict["billing_cycle_day_strategy"] = billing_cycle_day_strategy
        if billing_cycle_frequency is not UNSET:
            field_dict["billing_cycle_frequency"] = billing_cycle_frequency
        if due_day is not UNSET:
            field_dict["due_day"] = due_day
        if payment_due_interval is not UNSET:
            field_dict["payment_due_interval"] = payment_due_interval

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_product_min_payment_calculation import PolicyProductMinPaymentCalculation

        d = dict(src_dict)
        allocation_order = []
        _allocation_order = d.pop("allocation_order")
        for allocation_order_item_data in _allocation_order:
            allocation_order_item = PaymentAllocationOrderEnum(allocation_order_item_data)

            allocation_order.append(allocation_order_item)

        billing_cycle_day = d.pop("billing_cycle_day")

        min_payment_calculation = PolicyProductMinPaymentCalculation.from_dict(d.pop("min_payment_calculation"))

        _billing_cycle_day_strategy = d.pop("billing_cycle_day_strategy", UNSET)
        billing_cycle_day_strategy: PolicyProductPaymentConfigurationBillingCycleDayStrategy | Unset
        if isinstance(_billing_cycle_day_strategy, Unset):
            billing_cycle_day_strategy = UNSET
        else:
            billing_cycle_day_strategy = PolicyProductPaymentConfigurationBillingCycleDayStrategy(
                _billing_cycle_day_strategy
            )

        _billing_cycle_frequency = d.pop("billing_cycle_frequency", UNSET)
        billing_cycle_frequency: PolicyProductPaymentConfigurationBillingCycleFrequency | Unset
        if isinstance(_billing_cycle_frequency, Unset):
            billing_cycle_frequency = UNSET
        else:
            billing_cycle_frequency = PolicyProductPaymentConfigurationBillingCycleFrequency(_billing_cycle_frequency)

        due_day = d.pop("due_day", UNSET)

        payment_due_interval = d.pop("payment_due_interval", UNSET)

        policy_product_payment_configuration = cls(
            allocation_order=allocation_order,
            billing_cycle_day=billing_cycle_day,
            min_payment_calculation=min_payment_calculation,
            billing_cycle_day_strategy=billing_cycle_day_strategy,
            billing_cycle_frequency=billing_cycle_frequency,
            due_day=due_day,
            payment_due_interval=payment_due_interval,
        )

        policy_product_payment_configuration.additional_properties = d
        return policy_product_payment_configuration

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
