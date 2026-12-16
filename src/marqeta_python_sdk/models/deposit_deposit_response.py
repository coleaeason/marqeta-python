from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deposit_deposit_response_state import DepositDepositResponseState
from ..models.deposit_deposit_response_type import DepositDepositResponseType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DepositDepositResponse")


@_attrs_define
class DepositDepositResponse:
    """Contains information about a direct deposit.

    Attributes:
        amount (float | Unset): Amount being debited or credited.
        business_token (str | Unset): The unique identifier of the business account holder.
        company_discretionary_data (str | Unset): Company-specific data provided by the direct deposit originator.
        company_entry_description (str | Unset): Company-specific data provided by the direct deposit originator.
        company_identification (str | Unset): Alphanumeric code that identifies the direct deposit originator.
        company_name (str | Unset): Name of the direct deposit originator.
        created_time (datetime.datetime | Unset): Date and time when the direct deposit account was created.
        direct_deposit_account_token (str | Unset): The unique identifier of the direct deposit account.
        individual_identification_number (str | Unset): Accounting number by which the recipient is known to the direct
            deposit originator.
        individual_name (str | Unset): Name of the direct deposit recipient.
        last_modified_time (datetime.datetime | Unset): Date and time when the direct deposit account was last modified.
        settlement_date (datetime.datetime | Unset): Date and time when the credit or debit is applied.
        standard_entry_class_code (str | Unset): Three-letter code identifying the type of entry.
        state (DepositDepositResponseState | Unset): Current status of the direct deposit record.
        state_reason (str | Unset): Explanation for why the direct deposit record is in the current state.
        state_reason_code (str | Unset): Standard code describing the reason for the current state.
        token (str | Unset): The unique identifier of the direct deposit record.
        type_ (DepositDepositResponseType | Unset): Determines whether funds are being debited from or credited to the
            account.
        user_token (str | Unset): The unique identifier of the user account holder.
    """

    amount: float | Unset = UNSET
    business_token: str | Unset = UNSET
    company_discretionary_data: str | Unset = UNSET
    company_entry_description: str | Unset = UNSET
    company_identification: str | Unset = UNSET
    company_name: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    direct_deposit_account_token: str | Unset = UNSET
    individual_identification_number: str | Unset = UNSET
    individual_name: str | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    settlement_date: datetime.datetime | Unset = UNSET
    standard_entry_class_code: str | Unset = UNSET
    state: DepositDepositResponseState | Unset = UNSET
    state_reason: str | Unset = UNSET
    state_reason_code: str | Unset = UNSET
    token: str | Unset = UNSET
    type_: DepositDepositResponseType | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        business_token = self.business_token

        company_discretionary_data = self.company_discretionary_data

        company_entry_description = self.company_entry_description

        company_identification = self.company_identification

        company_name = self.company_name

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        direct_deposit_account_token = self.direct_deposit_account_token

        individual_identification_number = self.individual_identification_number

        individual_name = self.individual_name

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        settlement_date: str | Unset = UNSET
        if not isinstance(self.settlement_date, Unset):
            settlement_date = self.settlement_date.isoformat()

        standard_entry_class_code = self.standard_entry_class_code

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        state_reason = self.state_reason

        state_reason_code = self.state_reason_code

        token = self.token

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if company_discretionary_data is not UNSET:
            field_dict["company_discretionary_data"] = company_discretionary_data
        if company_entry_description is not UNSET:
            field_dict["company_entry_description"] = company_entry_description
        if company_identification is not UNSET:
            field_dict["company_identification"] = company_identification
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if direct_deposit_account_token is not UNSET:
            field_dict["direct_deposit_account_token"] = direct_deposit_account_token
        if individual_identification_number is not UNSET:
            field_dict["individual_identification_number"] = individual_identification_number
        if individual_name is not UNSET:
            field_dict["individual_name"] = individual_name
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if settlement_date is not UNSET:
            field_dict["settlement_date"] = settlement_date
        if standard_entry_class_code is not UNSET:
            field_dict["standard_entry_class_code"] = standard_entry_class_code
        if state is not UNSET:
            field_dict["state"] = state
        if state_reason is not UNSET:
            field_dict["state_reason"] = state_reason
        if state_reason_code is not UNSET:
            field_dict["state_reason_code"] = state_reason_code
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        business_token = d.pop("business_token", UNSET)

        company_discretionary_data = d.pop("company_discretionary_data", UNSET)

        company_entry_description = d.pop("company_entry_description", UNSET)

        company_identification = d.pop("company_identification", UNSET)

        company_name = d.pop("company_name", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        direct_deposit_account_token = d.pop("direct_deposit_account_token", UNSET)

        individual_identification_number = d.pop("individual_identification_number", UNSET)

        individual_name = d.pop("individual_name", UNSET)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        _settlement_date = d.pop("settlement_date", UNSET)
        settlement_date: datetime.datetime | Unset
        if isinstance(_settlement_date, Unset):
            settlement_date = UNSET
        else:
            settlement_date = datetime.datetime.fromisoformat(_settlement_date)

        standard_entry_class_code = d.pop("standard_entry_class_code", UNSET)

        _state = d.pop("state", UNSET)
        state: DepositDepositResponseState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = DepositDepositResponseState(_state)

        state_reason = d.pop("state_reason", UNSET)

        state_reason_code = d.pop("state_reason_code", UNSET)

        token = d.pop("token", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: DepositDepositResponseType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = DepositDepositResponseType(_type_)

        user_token = d.pop("user_token", UNSET)

        deposit_deposit_response = cls(
            amount=amount,
            business_token=business_token,
            company_discretionary_data=company_discretionary_data,
            company_entry_description=company_entry_description,
            company_identification=company_identification,
            company_name=company_name,
            created_time=created_time,
            direct_deposit_account_token=direct_deposit_account_token,
            individual_identification_number=individual_identification_number,
            individual_name=individual_name,
            last_modified_time=last_modified_time,
            settlement_date=settlement_date,
            standard_entry_class_code=standard_entry_class_code,
            state=state,
            state_reason=state_reason,
            state_reason_code=state_reason_code,
            token=token,
            type_=type_,
            user_token=user_token,
        )

        deposit_deposit_response.additional_properties = d
        return deposit_deposit_response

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
