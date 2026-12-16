from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.network_fee_model_credit_debit import NetworkFeeModelCreditDebit
from ..models.network_fee_model_type import NetworkFeeModelType
from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkFeeModel")


@_attrs_define
class NetworkFeeModel:
    """Contains card network fees assessed against the cardholder.

    Attributes:
        amount (float | Unset): Amount of the network fee.
        credit_debit (NetworkFeeModelCreditDebit | Unset): Indicates whether the fee is a credit or a debit.

            * *C* indicates a credit
            * *D* indicates a debit
        currency (str | Unset): Type of currency used when assessing a `CROSS_BORDER_ISSUER_FEE` or `INTERCHANGE_FEE` on
            Mastercard multi-currency transactions.
            Three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217 currency code, window="_blank"].
        type_ (NetworkFeeModelType | Unset): Type of fee assessed by the card network.
    """

    amount: float | Unset = UNSET
    credit_debit: NetworkFeeModelCreditDebit | Unset = UNSET
    currency: str | Unset = UNSET
    type_: NetworkFeeModelType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        credit_debit: str | Unset = UNSET
        if not isinstance(self.credit_debit, Unset):
            credit_debit = self.credit_debit.value

        currency = self.currency

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if credit_debit is not UNSET:
            field_dict["credit_debit"] = credit_debit
        if currency is not UNSET:
            field_dict["currency"] = currency
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        _credit_debit = d.pop("credit_debit", UNSET)
        credit_debit: NetworkFeeModelCreditDebit | Unset
        if isinstance(_credit_debit, Unset):
            credit_debit = UNSET
        else:
            credit_debit = NetworkFeeModelCreditDebit(_credit_debit)

        currency = d.pop("currency", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: NetworkFeeModelType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = NetworkFeeModelType(_type_)

        network_fee_model = cls(
            amount=amount,
            credit_debit=credit_debit,
            currency=currency,
            type_=type_,
        )

        network_fee_model.additional_properties = d
        return network_fee_model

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
