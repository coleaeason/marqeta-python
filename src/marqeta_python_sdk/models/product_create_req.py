from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balance_type import BalanceType
from ..models.currency_code import CurrencyCode
from ..models.payment_allocation_order_enum import PaymentAllocationOrderEnum
from ..models.product_classification import ProductClassification
from ..models.product_sub_type import ProductSubType
from ..models.product_type import ProductType
from ..models.resource_status import ResourceStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.interest_calculation import InterestCalculation
    from ..models.product_config import ProductConfig
    from ..models.product_credit_line import ProductCreditLine
    from ..models.product_min_payment_calculation import ProductMinPaymentCalculation


T = TypeVar("T", bound="ProductCreateReq")


@_attrs_define
class ProductCreateReq:
    """Specifies shared details for a credit program.

    Once set to `ACTIVE`, cannot be edited or deleted.

        Attributes:
            card_product_tokens (list[str]): One or more associated card product tokens.
            classification (ProductClassification): Specifies for whom the credit product is intended.

                * `CONSUMER` - The credit product is intended for individual consumers.
                * `SMALL_AND_MEDIUM_BUSINESS` - The credit product is intended for small and medium business.
            config (ProductConfig): Contains information on configurations for billing cycle day, payment due day, and fees.
            credit_line (ProductCreditLine): Contains information on the credit line range.
            currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
                currency code, window="_blank"].
            interest_calculation (InterestCalculation): Contains the configurations for interest calculation.
            min_payment_flat_amount (float): Minimum payment, expressed as a flat amount, due on the payment due day.
            min_payment_percentage (float): Minimum payment, expressed as a percentage of the total statement balance, due
                on the payment due day.
            name (str): Name of the credit product.
            payment_allocation_order (list[PaymentAllocationOrderEnum]): Ordered list of balance types to which payments are
                allocated, from first to last.
            product_sub_type (ProductSubType): Subtype of the credit product type.

                * `CREDIT_CARD` - Card that enables the cardholder to make purchases on credit.
                * `SECURED_CARD` - Card backed by a user-funded deposit that enables the cardholder to make purchases on credit.
            product_type (ProductType): Type of credit product.

                `REVOLVING` - Allows users to continuously borrow and pay debts up to the credit limit.
            usage (list[BalanceType]): One or more usage types for the credit product.
            description (str | Unset): Description of the credit product.
            min_payment_calculation (ProductMinPaymentCalculation | Unset): Contains information used to calculate the
                minimum payment amount.
            status (ResourceStatus | Unset): Status of the credit product.

                * `DRAFT` - The credit product is in the process of being created.
                * `PENDING_APPROVAL` - The credit product has been created and is awaiting approval.
                * `SENT_FOR_REVISION` - The credit product has been returned for revision.
                * `ACTIVE` - The credit product is active.
                * `REJECTED` - The credit product has been rejected; this status cannot be changed.
                * `ARCHIVED` - The previously active credit product has been archived.
            token (str | Unset): Unique identifier of the credit product.
    """

    card_product_tokens: list[str]
    classification: ProductClassification
    config: ProductConfig
    credit_line: ProductCreditLine
    currency_code: CurrencyCode
    interest_calculation: InterestCalculation
    min_payment_flat_amount: float
    min_payment_percentage: float
    name: str
    payment_allocation_order: list[PaymentAllocationOrderEnum]
    product_sub_type: ProductSubType
    product_type: ProductType
    usage: list[BalanceType]
    description: str | Unset = UNSET
    min_payment_calculation: ProductMinPaymentCalculation | Unset = UNSET
    status: ResourceStatus | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_product_tokens = self.card_product_tokens

        classification = self.classification.value

        config = self.config.to_dict()

        credit_line = self.credit_line.to_dict()

        currency_code = self.currency_code.value

        interest_calculation = self.interest_calculation.to_dict()

        min_payment_flat_amount = self.min_payment_flat_amount

        min_payment_percentage = self.min_payment_percentage

        name = self.name

        payment_allocation_order = []
        for payment_allocation_order_item_data in self.payment_allocation_order:
            payment_allocation_order_item = payment_allocation_order_item_data.value
            payment_allocation_order.append(payment_allocation_order_item)

        product_sub_type = self.product_sub_type.value

        product_type = self.product_type.value

        usage = []
        for usage_item_data in self.usage:
            usage_item = usage_item_data.value
            usage.append(usage_item)

        description = self.description

        min_payment_calculation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_payment_calculation, Unset):
            min_payment_calculation = self.min_payment_calculation.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_product_tokens": card_product_tokens,
                "classification": classification,
                "config": config,
                "credit_line": credit_line,
                "currency_code": currency_code,
                "interest_calculation": interest_calculation,
                "min_payment_flat_amount": min_payment_flat_amount,
                "min_payment_percentage": min_payment_percentage,
                "name": name,
                "payment_allocation_order": payment_allocation_order,
                "product_sub_type": product_sub_type,
                "product_type": product_type,
                "usage": usage,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if min_payment_calculation is not UNSET:
            field_dict["min_payment_calculation"] = min_payment_calculation
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.interest_calculation import InterestCalculation
        from ..models.product_config import ProductConfig
        from ..models.product_credit_line import ProductCreditLine
        from ..models.product_min_payment_calculation import ProductMinPaymentCalculation

        d = dict(src_dict)
        card_product_tokens = cast(list[str], d.pop("card_product_tokens"))

        classification = ProductClassification(d.pop("classification"))

        config = ProductConfig.from_dict(d.pop("config"))

        credit_line = ProductCreditLine.from_dict(d.pop("credit_line"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        interest_calculation = InterestCalculation.from_dict(d.pop("interest_calculation"))

        min_payment_flat_amount = d.pop("min_payment_flat_amount")

        min_payment_percentage = d.pop("min_payment_percentage")

        name = d.pop("name")

        payment_allocation_order = []
        _payment_allocation_order = d.pop("payment_allocation_order")
        for payment_allocation_order_item_data in _payment_allocation_order:
            payment_allocation_order_item = PaymentAllocationOrderEnum(payment_allocation_order_item_data)

            payment_allocation_order.append(payment_allocation_order_item)

        product_sub_type = ProductSubType(d.pop("product_sub_type"))

        product_type = ProductType(d.pop("product_type"))

        usage = []
        _usage = d.pop("usage")
        for usage_item_data in _usage:
            usage_item = BalanceType(usage_item_data)

            usage.append(usage_item)

        description = d.pop("description", UNSET)

        _min_payment_calculation = d.pop("min_payment_calculation", UNSET)
        min_payment_calculation: ProductMinPaymentCalculation | Unset
        if isinstance(_min_payment_calculation, Unset):
            min_payment_calculation = UNSET
        else:
            min_payment_calculation = ProductMinPaymentCalculation.from_dict(_min_payment_calculation)

        _status = d.pop("status", UNSET)
        status: ResourceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ResourceStatus(_status)

        token = d.pop("token", UNSET)

        product_create_req = cls(
            card_product_tokens=card_product_tokens,
            classification=classification,
            config=config,
            credit_line=credit_line,
            currency_code=currency_code,
            interest_calculation=interest_calculation,
            min_payment_flat_amount=min_payment_flat_amount,
            min_payment_percentage=min_payment_percentage,
            name=name,
            payment_allocation_order=payment_allocation_order,
            product_sub_type=product_sub_type,
            product_type=product_type,
            usage=usage,
            description=description,
            min_payment_calculation=min_payment_calculation,
            status=status,
            token=token,
        )

        product_create_req.additional_properties = d
        return product_create_req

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
