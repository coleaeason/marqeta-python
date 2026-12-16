from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balance_type import BalanceType
from ..models.currency_code import CurrencyCode
from ..models.product_classification import ProductClassification
from ..models.product_sub_type import ProductSubType
from ..models.product_type import ProductType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.interest_calculation import InterestCalculation
    from ..models.policy_product_card_product_response import PolicyProductCardProductResponse
    from ..models.policy_product_payment_configuration import PolicyProductPaymentConfiguration
    from ..models.product_credit_line import ProductCreditLine


T = TypeVar("T", bound="PolicyProductResponse")


@_attrs_define
class PolicyProductResponse:
    """Contains information on the credit product policy.

    Attributes:
        card_products (list[PolicyProductCardProductResponse] | Unset): One or more card products associated with the
            credit product policy.
        classification (ProductClassification | Unset): Specifies for whom the credit product is intended.

            * `CONSUMER` - The credit product is intended for individual consumers.
            * `SMALL_AND_MEDIUM_BUSINESS` - The credit product is intended for small and medium business.
        created_time (datetime.datetime | Unset): Date and time when the credit product policy was created on Marqeta's
            credit platform, in UTC.
        credit_line (ProductCreditLine | Unset): Contains information on the credit line range.
        currency_code (CurrencyCode | Unset): Valid three-digit link:https://www.iso.org/iso-4217-currency-
            codes.html[ISO 4217 currency code, window="_blank"].
        description (str | Unset): Description of the credit product policy.
        interest_calculation (InterestCalculation | Unset): Contains the configurations for interest calculation.
        name (str | Unset): Name of the credit product policy.
        payments (PolicyProductPaymentConfiguration | Unset): Contains the configurations for billing cycle day, payment
            due day, and fees.
        product_sub_type (ProductSubType | Unset): Subtype of the credit product type.

            * `CREDIT_CARD` - Card that enables the cardholder to make purchases on credit.
            * `SECURED_CARD` - Card backed by a user-funded deposit that enables the cardholder to make purchases on credit.
        product_type (ProductType | Unset): Type of credit product.

            `REVOLVING` - Allows users to continuously borrow and pay debts up to the credit limit.
        token (str | Unset): Unique identifier of the credit product policy.
        updated_time (datetime.datetime | Unset): Date and time when the credit product policy was last updated on
            Marqeta's credit platform, in UTC.
        usage (list[BalanceType] | Unset): One or more usage types for the credit product policy.
    """

    card_products: list[PolicyProductCardProductResponse] | Unset = UNSET
    classification: ProductClassification | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    credit_line: ProductCreditLine | Unset = UNSET
    currency_code: CurrencyCode | Unset = UNSET
    description: str | Unset = UNSET
    interest_calculation: InterestCalculation | Unset = UNSET
    name: str | Unset = UNSET
    payments: PolicyProductPaymentConfiguration | Unset = UNSET
    product_sub_type: ProductSubType | Unset = UNSET
    product_type: ProductType | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    usage: list[BalanceType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.card_products, Unset):
            card_products = []
            for card_products_item_data in self.card_products:
                card_products_item = card_products_item_data.to_dict()
                card_products.append(card_products_item)

        classification: str | Unset = UNSET
        if not isinstance(self.classification, Unset):
            classification = self.classification.value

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

        name = self.name

        payments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payments, Unset):
            payments = self.payments.to_dict()

        product_sub_type: str | Unset = UNSET
        if not isinstance(self.product_sub_type, Unset):
            product_sub_type = self.product_sub_type.value

        product_type: str | Unset = UNSET
        if not isinstance(self.product_type, Unset):
            product_type = self.product_type.value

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
        if card_products is not UNSET:
            field_dict["card_products"] = card_products
        if classification is not UNSET:
            field_dict["classification"] = classification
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
        if name is not UNSET:
            field_dict["name"] = name
        if payments is not UNSET:
            field_dict["payments"] = payments
        if product_sub_type is not UNSET:
            field_dict["product_sub_type"] = product_sub_type
        if product_type is not UNSET:
            field_dict["product_type"] = product_type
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
        from ..models.policy_product_card_product_response import PolicyProductCardProductResponse
        from ..models.policy_product_payment_configuration import PolicyProductPaymentConfiguration
        from ..models.product_credit_line import ProductCreditLine

        d = dict(src_dict)
        _card_products = d.pop("card_products", UNSET)
        card_products: list[PolicyProductCardProductResponse] | Unset = UNSET
        if _card_products is not UNSET:
            card_products = []
            for card_products_item_data in _card_products:
                card_products_item = PolicyProductCardProductResponse.from_dict(card_products_item_data)

                card_products.append(card_products_item)

        _classification = d.pop("classification", UNSET)
        classification: ProductClassification | Unset
        if isinstance(_classification, Unset):
            classification = UNSET
        else:
            classification = ProductClassification(_classification)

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

        name = d.pop("name", UNSET)

        _payments = d.pop("payments", UNSET)
        payments: PolicyProductPaymentConfiguration | Unset
        if isinstance(_payments, Unset):
            payments = UNSET
        else:
            payments = PolicyProductPaymentConfiguration.from_dict(_payments)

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

        policy_product_response = cls(
            card_products=card_products,
            classification=classification,
            created_time=created_time,
            credit_line=credit_line,
            currency_code=currency_code,
            description=description,
            interest_calculation=interest_calculation,
            name=name,
            payments=payments,
            product_sub_type=product_sub_type,
            product_type=product_type,
            token=token,
            updated_time=updated_time,
            usage=usage,
        )

        policy_product_response.additional_properties = d
        return policy_product_response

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
