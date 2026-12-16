from __future__ import annotations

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
    from ..models.policy_product_card_product_req import PolicyProductCardProductReq
    from ..models.policy_product_payment_configuration import PolicyProductPaymentConfiguration
    from ..models.product_credit_line import ProductCreditLine


T = TypeVar("T", bound="PolicyProductCreateReq")


@_attrs_define
class PolicyProductCreateReq:
    """Request details for a credit product policy.

    Attributes:
        card_products (list[PolicyProductCardProductReq]): One or more card products associated with the credit product
            policy.
        classification (ProductClassification): Specifies for whom the credit product is intended.

            * `CONSUMER` - The credit product is intended for individual consumers.
            * `SMALL_AND_MEDIUM_BUSINESS` - The credit product is intended for small and medium business.
        credit_line (ProductCreditLine): Contains information on the credit line range.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        interest_calculation (InterestCalculation): Contains the configurations for interest calculation.
        name (str): Name of the credit product policy.
        payments (PolicyProductPaymentConfiguration): Contains the configurations for billing cycle day, payment due
            day, and fees.
        product_sub_type (ProductSubType): Subtype of the credit product type.

            * `CREDIT_CARD` - Card that enables the cardholder to make purchases on credit.
            * `SECURED_CARD` - Card backed by a user-funded deposit that enables the cardholder to make purchases on credit.
        product_type (ProductType): Type of credit product.

            `REVOLVING` - Allows users to continuously borrow and pay debts up to the credit limit.
        usage (list[BalanceType]): One or more usage types for the credit product policy.
        description (str | Unset): Description of the credit product policy.
        token (str | Unset): Unique identifier of the credit product policy.
    """

    card_products: list[PolicyProductCardProductReq]
    classification: ProductClassification
    credit_line: ProductCreditLine
    currency_code: CurrencyCode
    interest_calculation: InterestCalculation
    name: str
    payments: PolicyProductPaymentConfiguration
    product_sub_type: ProductSubType
    product_type: ProductType
    usage: list[BalanceType]
    description: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_products = []
        for card_products_item_data in self.card_products:
            card_products_item = card_products_item_data.to_dict()
            card_products.append(card_products_item)

        classification = self.classification.value

        credit_line = self.credit_line.to_dict()

        currency_code = self.currency_code.value

        interest_calculation = self.interest_calculation.to_dict()

        name = self.name

        payments = self.payments.to_dict()

        product_sub_type = self.product_sub_type.value

        product_type = self.product_type.value

        usage = []
        for usage_item_data in self.usage:
            usage_item = usage_item_data.value
            usage.append(usage_item)

        description = self.description

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_products": card_products,
                "classification": classification,
                "credit_line": credit_line,
                "currency_code": currency_code,
                "interest_calculation": interest_calculation,
                "name": name,
                "payments": payments,
                "product_sub_type": product_sub_type,
                "product_type": product_type,
                "usage": usage,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.interest_calculation import InterestCalculation
        from ..models.policy_product_card_product_req import PolicyProductCardProductReq
        from ..models.policy_product_payment_configuration import PolicyProductPaymentConfiguration
        from ..models.product_credit_line import ProductCreditLine

        d = dict(src_dict)
        card_products = []
        _card_products = d.pop("card_products")
        for card_products_item_data in _card_products:
            card_products_item = PolicyProductCardProductReq.from_dict(card_products_item_data)

            card_products.append(card_products_item)

        classification = ProductClassification(d.pop("classification"))

        credit_line = ProductCreditLine.from_dict(d.pop("credit_line"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        interest_calculation = InterestCalculation.from_dict(d.pop("interest_calculation"))

        name = d.pop("name")

        payments = PolicyProductPaymentConfiguration.from_dict(d.pop("payments"))

        product_sub_type = ProductSubType(d.pop("product_sub_type"))

        product_type = ProductType(d.pop("product_type"))

        usage = []
        _usage = d.pop("usage")
        for usage_item_data in _usage:
            usage_item = BalanceType(usage_item_data)

            usage.append(usage_item)

        description = d.pop("description", UNSET)

        token = d.pop("token", UNSET)

        policy_product_create_req = cls(
            card_products=card_products,
            classification=classification,
            credit_line=credit_line,
            currency_code=currency_code,
            interest_calculation=interest_calculation,
            name=name,
            payments=payments,
            product_sub_type=product_sub_type,
            product_type=product_type,
            usage=usage,
            description=description,
            token=token,
        )

        policy_product_create_req.additional_properties = d
        return policy_product_create_req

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
