from __future__ import annotations

import datetime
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


T = TypeVar("T", bound="ProductResponse")


@_attrs_define
class ProductResponse:
    """Specifies shared details for a credit program.

    Once set to `ACTIVE`, cannot be edited or deleted.

        Attributes:
            card_product_tokens (list[str] | Unset): One or more associated card product tokens.
            classification (ProductClassification | Unset): Specifies for whom the credit product is intended.

                * `CONSUMER` - The credit product is intended for individual consumers.
                * `SMALL_AND_MEDIUM_BUSINESS` - The credit product is intended for small and medium business.
            config (ProductConfig | Unset): Contains information on configurations for billing cycle day, payment due day,
                and fees.
            created_time (datetime.datetime | Unset): Date and time when the credit product was created on Marqeta's credit
                platform, in UTC.
            credit_line (ProductCreditLine | Unset): Contains information on the credit line range.
            currency_code (CurrencyCode | Unset): Valid three-digit link:https://www.iso.org/iso-4217-currency-
                codes.html[ISO 4217 currency code, window="_blank"].
            description (str | Unset): Description of the credit product.
            interest_calculation (InterestCalculation | Unset): Contains the configurations for interest calculation.
            min_payment_calculation (ProductMinPaymentCalculation | Unset): Contains information used to calculate the
                minimum payment amount.
            min_payment_flat_amount (float | Unset): Minimum payment, expressed as a flat amount, due on the payment due
                day.
            min_payment_percentage (float | Unset): Minimum payment, expressed as a percentage of the total statement
                balance, due on the payment due day.
            name (str | Unset): Name of the credit product.
            parent_product_token (str | Unset): Unique identifier of the parent credit product.
            payment_allocation_order (list[PaymentAllocationOrderEnum] | Unset): Ordered list of balance types to which
                payments are allocated, from first to last.
            product_sub_type (ProductSubType | Unset): Subtype of the credit product type.

                * `CREDIT_CARD` - Card that enables the cardholder to make purchases on credit.
                * `SECURED_CARD` - Card backed by a user-funded deposit that enables the cardholder to make purchases on credit.
            product_type (ProductType | Unset): Type of credit product.

                `REVOLVING` - Allows users to continuously borrow and pay debts up to the credit limit.
            status (ResourceStatus | Unset): Status of the credit product.

                * `DRAFT` - The credit product is in the process of being created.
                * `PENDING_APPROVAL` - The credit product has been created and is awaiting approval.
                * `SENT_FOR_REVISION` - The credit product has been returned for revision.
                * `ACTIVE` - The credit product is active.
                * `REJECTED` - The credit product has been rejected; this status cannot be changed.
                * `ARCHIVED` - The previously active credit product has been archived.
            token (str | Unset): Unique identifier of the credit product.
            updated_time (datetime.datetime | Unset): Date and time when the credit product was last updated on Marqeta's
                credit platform, in UTC.
            usage (list[BalanceType] | Unset): One or more usage types for the credit product.
    """

    card_product_tokens: list[str] | Unset = UNSET
    classification: ProductClassification | Unset = UNSET
    config: ProductConfig | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    credit_line: ProductCreditLine | Unset = UNSET
    currency_code: CurrencyCode | Unset = UNSET
    description: str | Unset = UNSET
    interest_calculation: InterestCalculation | Unset = UNSET
    min_payment_calculation: ProductMinPaymentCalculation | Unset = UNSET
    min_payment_flat_amount: float | Unset = UNSET
    min_payment_percentage: float | Unset = UNSET
    name: str | Unset = UNSET
    parent_product_token: str | Unset = UNSET
    payment_allocation_order: list[PaymentAllocationOrderEnum] | Unset = UNSET
    product_sub_type: ProductSubType | Unset = UNSET
    product_type: ProductType | Unset = UNSET
    status: ResourceStatus | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    usage: list[BalanceType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_product_tokens: list[str] | Unset = UNSET
        if not isinstance(self.card_product_tokens, Unset):
            card_product_tokens = self.card_product_tokens

        classification: str | Unset = UNSET
        if not isinstance(self.classification, Unset):
            classification = self.classification.value

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        credit_line: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit_line, Unset):
            credit_line = self.credit_line.to_dict()

        currency_code: str | Unset = UNSET
        if not isinstance(self.currency_code, Unset):
            currency_code = self.currency_code.value

        description = self.description

        interest_calculation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interest_calculation, Unset):
            interest_calculation = self.interest_calculation.to_dict()

        min_payment_calculation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_payment_calculation, Unset):
            min_payment_calculation = self.min_payment_calculation.to_dict()

        min_payment_flat_amount = self.min_payment_flat_amount

        min_payment_percentage = self.min_payment_percentage

        name = self.name

        parent_product_token = self.parent_product_token

        payment_allocation_order: list[str] | Unset = UNSET
        if not isinstance(self.payment_allocation_order, Unset):
            payment_allocation_order = []
            for payment_allocation_order_item_data in self.payment_allocation_order:
                payment_allocation_order_item = payment_allocation_order_item_data.value
                payment_allocation_order.append(payment_allocation_order_item)

        product_sub_type: str | Unset = UNSET
        if not isinstance(self.product_sub_type, Unset):
            product_sub_type = self.product_sub_type.value

        product_type: str | Unset = UNSET
        if not isinstance(self.product_type, Unset):
            product_type = self.product_type.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        usage: list[str] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = []
            for usage_item_data in self.usage:
                usage_item = usage_item_data.value
                usage.append(usage_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card_product_tokens is not UNSET:
            field_dict["card_product_tokens"] = card_product_tokens
        if classification is not UNSET:
            field_dict["classification"] = classification
        if config is not UNSET:
            field_dict["config"] = config
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if credit_line is not UNSET:
            field_dict["credit_line"] = credit_line
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if description is not UNSET:
            field_dict["description"] = description
        if interest_calculation is not UNSET:
            field_dict["interest_calculation"] = interest_calculation
        if min_payment_calculation is not UNSET:
            field_dict["min_payment_calculation"] = min_payment_calculation
        if min_payment_flat_amount is not UNSET:
            field_dict["min_payment_flat_amount"] = min_payment_flat_amount
        if min_payment_percentage is not UNSET:
            field_dict["min_payment_percentage"] = min_payment_percentage
        if name is not UNSET:
            field_dict["name"] = name
        if parent_product_token is not UNSET:
            field_dict["parent_product_token"] = parent_product_token
        if payment_allocation_order is not UNSET:
            field_dict["payment_allocation_order"] = payment_allocation_order
        if product_sub_type is not UNSET:
            field_dict["product_sub_type"] = product_sub_type
        if product_type is not UNSET:
            field_dict["product_type"] = product_type
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.interest_calculation import InterestCalculation
        from ..models.product_config import ProductConfig
        from ..models.product_credit_line import ProductCreditLine
        from ..models.product_min_payment_calculation import ProductMinPaymentCalculation

        d = dict(src_dict)
        card_product_tokens = cast(list[str], d.pop("card_product_tokens", UNSET))

        _classification = d.pop("classification", UNSET)
        classification: ProductClassification | Unset
        if isinstance(_classification, Unset):
            classification = UNSET
        else:
            classification = ProductClassification(_classification)

        _config = d.pop("config", UNSET)
        config: ProductConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = ProductConfig.from_dict(_config)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _credit_line = d.pop("credit_line", UNSET)
        credit_line: ProductCreditLine | Unset
        if isinstance(_credit_line, Unset):
            credit_line = UNSET
        else:
            credit_line = ProductCreditLine.from_dict(_credit_line)

        _currency_code = d.pop("currency_code", UNSET)
        currency_code: CurrencyCode | Unset
        if isinstance(_currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = CurrencyCode(_currency_code)

        description = d.pop("description", UNSET)

        _interest_calculation = d.pop("interest_calculation", UNSET)
        interest_calculation: InterestCalculation | Unset
        if isinstance(_interest_calculation, Unset):
            interest_calculation = UNSET
        else:
            interest_calculation = InterestCalculation.from_dict(_interest_calculation)

        _min_payment_calculation = d.pop("min_payment_calculation", UNSET)
        min_payment_calculation: ProductMinPaymentCalculation | Unset
        if isinstance(_min_payment_calculation, Unset):
            min_payment_calculation = UNSET
        else:
            min_payment_calculation = ProductMinPaymentCalculation.from_dict(_min_payment_calculation)

        min_payment_flat_amount = d.pop("min_payment_flat_amount", UNSET)

        min_payment_percentage = d.pop("min_payment_percentage", UNSET)

        name = d.pop("name", UNSET)

        parent_product_token = d.pop("parent_product_token", UNSET)

        _payment_allocation_order = d.pop("payment_allocation_order", UNSET)
        payment_allocation_order: list[PaymentAllocationOrderEnum] | Unset = UNSET
        if _payment_allocation_order is not UNSET:
            payment_allocation_order = []
            for payment_allocation_order_item_data in _payment_allocation_order:
                payment_allocation_order_item = PaymentAllocationOrderEnum(payment_allocation_order_item_data)

                payment_allocation_order.append(payment_allocation_order_item)

        _product_sub_type = d.pop("product_sub_type", UNSET)
        product_sub_type: ProductSubType | Unset
        if isinstance(_product_sub_type, Unset):
            product_sub_type = UNSET
        else:
            product_sub_type = ProductSubType(_product_sub_type)

        _product_type = d.pop("product_type", UNSET)
        product_type: ProductType | Unset
        if isinstance(_product_type, Unset):
            product_type = UNSET
        else:
            product_type = ProductType(_product_type)

        _status = d.pop("status", UNSET)
        status: ResourceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ResourceStatus(_status)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        _usage = d.pop("usage", UNSET)
        usage: list[BalanceType] | Unset = UNSET
        if _usage is not UNSET:
            usage = []
            for usage_item_data in _usage:
                usage_item = BalanceType(usage_item_data)

                usage.append(usage_item)

        product_response = cls(
            card_product_tokens=card_product_tokens,
            classification=classification,
            config=config,
            created_time=created_time,
            credit_line=credit_line,
            currency_code=currency_code,
            description=description,
            interest_calculation=interest_calculation,
            min_payment_calculation=min_payment_calculation,
            min_payment_flat_amount=min_payment_flat_amount,
            min_payment_percentage=min_payment_percentage,
            name=name,
            parent_product_token=parent_product_token,
            payment_allocation_order=payment_allocation_order,
            product_sub_type=product_sub_type,
            product_type=product_type,
            status=status,
            token=token,
            updated_time=updated_time,
            usage=usage,
        )

        product_response.additional_properties = d
        return product_response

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
