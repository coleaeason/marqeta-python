from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.direct_deposit_request_type import DirectDepositRequestType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectDepositRequest")


@_attrs_define
class DirectDepositRequest:
    """
    Attributes:
        account_number (str):
        amount (float):
        settlement_date (datetime.datetime):
        type_ (DirectDepositRequestType):
        company_discretionary_data (str | Unset):
        company_entry_description (str | Unset):
        company_identification (str | Unset):
        company_name (str | Unset):
        early_pay_eligible (bool | Unset):  Default: False.
        individual_identification_number (str | Unset):
        individual_name (str | Unset):
        standard_entry_class_code (str | Unset):
        token (str | Unset):
    """

    account_number: str
    amount: float
    settlement_date: datetime.datetime
    type_: DirectDepositRequestType
    company_discretionary_data: str | Unset = UNSET
    company_entry_description: str | Unset = UNSET
    company_identification: str | Unset = UNSET
    company_name: str | Unset = UNSET
    early_pay_eligible: bool | Unset = False
    individual_identification_number: str | Unset = UNSET
    individual_name: str | Unset = UNSET
    standard_entry_class_code: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        amount = self.amount

        settlement_date = self.settlement_date.isoformat()

        type_ = self.type_.value

        company_discretionary_data = self.company_discretionary_data

        company_entry_description = self.company_entry_description

        company_identification = self.company_identification

        company_name = self.company_name

        early_pay_eligible = self.early_pay_eligible

        individual_identification_number = self.individual_identification_number

        individual_name = self.individual_name

        standard_entry_class_code = self.standard_entry_class_code

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_number": account_number,
                "amount": amount,
                "settlement_date": settlement_date,
                "type": type_,
            }
        )
        if company_discretionary_data is not UNSET:
            field_dict["company_discretionary_data"] = company_discretionary_data
        if company_entry_description is not UNSET:
            field_dict["company_entry_description"] = company_entry_description
        if company_identification is not UNSET:
            field_dict["company_identification"] = company_identification
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if early_pay_eligible is not UNSET:
            field_dict["earlyPayEligible"] = early_pay_eligible
        if individual_identification_number is not UNSET:
            field_dict["individual_identification_number"] = individual_identification_number
        if individual_name is not UNSET:
            field_dict["individual_name"] = individual_name
        if standard_entry_class_code is not UNSET:
            field_dict["standard_entry_class_code"] = standard_entry_class_code
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_number = d.pop("account_number")

        amount = d.pop("amount")

        settlement_date = datetime.datetime.fromisoformat(d.pop("settlement_date"))

        type_ = DirectDepositRequestType(d.pop("type"))

        company_discretionary_data = d.pop("company_discretionary_data", UNSET)

        company_entry_description = d.pop("company_entry_description", UNSET)

        company_identification = d.pop("company_identification", UNSET)

        company_name = d.pop("company_name", UNSET)

        early_pay_eligible = d.pop("earlyPayEligible", UNSET)

        individual_identification_number = d.pop("individual_identification_number", UNSET)

        individual_name = d.pop("individual_name", UNSET)

        standard_entry_class_code = d.pop("standard_entry_class_code", UNSET)

        token = d.pop("token", UNSET)

        direct_deposit_request = cls(
            account_number=account_number,
            amount=amount,
            settlement_date=settlement_date,
            type_=type_,
            company_discretionary_data=company_discretionary_data,
            company_entry_description=company_entry_description,
            company_identification=company_identification,
            company_name=company_name,
            early_pay_eligible=early_pay_eligible,
            individual_identification_number=individual_identification_number,
            individual_name=individual_name,
            standard_entry_class_code=standard_entry_class_code,
            token=token,
        )

        direct_deposit_request.additional_properties = d
        return direct_deposit_request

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
