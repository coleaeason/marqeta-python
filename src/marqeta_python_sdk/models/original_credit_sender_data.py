from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.original_credit_sender_data_deferred_hold_by import OriginalCreditSenderDataDeferredHoldBy
from ..models.original_credit_sender_data_funding_source import OriginalCreditSenderDataFundingSource
from ..models.original_credit_sender_data_sender_account_type import OriginalCreditSenderDataSenderAccountType
from ..models.original_credit_sender_data_transaction_purpose import OriginalCreditSenderDataTransactionPurpose
from ..types import UNSET, Unset

T = TypeVar("T", bound="OriginalCreditSenderData")


@_attrs_define
class OriginalCreditSenderData:
    """
    Attributes:
        funding_source (OriginalCreditSenderDataFundingSource):
        deferred_hold_by (OriginalCreditSenderDataDeferredHoldBy | Unset):
        fast_funds_enabled (bool | Unset):
        sender_account_number (str | Unset):
        sender_account_type (OriginalCreditSenderDataSenderAccountType | Unset):
        sender_address (str | Unset):
        sender_city (str | Unset):
        sender_country (str | Unset):
        sender_name (str | Unset):
        sender_reference_number (str | Unset):
        sender_state (str | Unset):
        transaction_purpose (OriginalCreditSenderDataTransactionPurpose | Unset):
        unique_transaction_reference_number (str | Unset):
        visa_transaction_purpose (str | Unset):
    """

    funding_source: OriginalCreditSenderDataFundingSource
    deferred_hold_by: OriginalCreditSenderDataDeferredHoldBy | Unset = UNSET
    fast_funds_enabled: bool | Unset = UNSET
    sender_account_number: str | Unset = UNSET
    sender_account_type: OriginalCreditSenderDataSenderAccountType | Unset = UNSET
    sender_address: str | Unset = UNSET
    sender_city: str | Unset = UNSET
    sender_country: str | Unset = UNSET
    sender_name: str | Unset = UNSET
    sender_reference_number: str | Unset = UNSET
    sender_state: str | Unset = UNSET
    transaction_purpose: OriginalCreditSenderDataTransactionPurpose | Unset = UNSET
    unique_transaction_reference_number: str | Unset = UNSET
    visa_transaction_purpose: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        funding_source = self.funding_source.value

        deferred_hold_by: str | Unset = UNSET
        if not isinstance(self.deferred_hold_by, Unset):
            deferred_hold_by = self.deferred_hold_by.value

        fast_funds_enabled = self.fast_funds_enabled

        sender_account_number = self.sender_account_number

        sender_account_type: str | Unset = UNSET
        if not isinstance(self.sender_account_type, Unset):
            sender_account_type = self.sender_account_type.value

        sender_address = self.sender_address

        sender_city = self.sender_city

        sender_country = self.sender_country

        sender_name = self.sender_name

        sender_reference_number = self.sender_reference_number

        sender_state = self.sender_state

        transaction_purpose: str | Unset = UNSET
        if not isinstance(self.transaction_purpose, Unset):
            transaction_purpose = self.transaction_purpose.value

        unique_transaction_reference_number = self.unique_transaction_reference_number

        visa_transaction_purpose = self.visa_transaction_purpose

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "funding_source": funding_source,
            }
        )
        if deferred_hold_by is not UNSET:
            field_dict["deferred_hold_by"] = deferred_hold_by
        if fast_funds_enabled is not UNSET:
            field_dict["fast_funds_enabled"] = fast_funds_enabled
        if sender_account_number is not UNSET:
            field_dict["sender_account_number"] = sender_account_number
        if sender_account_type is not UNSET:
            field_dict["sender_account_type"] = sender_account_type
        if sender_address is not UNSET:
            field_dict["sender_address"] = sender_address
        if sender_city is not UNSET:
            field_dict["sender_city"] = sender_city
        if sender_country is not UNSET:
            field_dict["sender_country"] = sender_country
        if sender_name is not UNSET:
            field_dict["sender_name"] = sender_name
        if sender_reference_number is not UNSET:
            field_dict["sender_reference_number"] = sender_reference_number
        if sender_state is not UNSET:
            field_dict["sender_state"] = sender_state
        if transaction_purpose is not UNSET:
            field_dict["transaction_purpose"] = transaction_purpose
        if unique_transaction_reference_number is not UNSET:
            field_dict["unique_transaction_reference_number"] = unique_transaction_reference_number
        if visa_transaction_purpose is not UNSET:
            field_dict["visa_transaction_purpose"] = visa_transaction_purpose

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        funding_source = OriginalCreditSenderDataFundingSource(d.pop("funding_source"))

        _deferred_hold_by = d.pop("deferred_hold_by", UNSET)
        deferred_hold_by: OriginalCreditSenderDataDeferredHoldBy | Unset
        if isinstance(_deferred_hold_by, Unset):
            deferred_hold_by = UNSET
        else:
            deferred_hold_by = OriginalCreditSenderDataDeferredHoldBy(_deferred_hold_by)

        fast_funds_enabled = d.pop("fast_funds_enabled", UNSET)

        sender_account_number = d.pop("sender_account_number", UNSET)

        _sender_account_type = d.pop("sender_account_type", UNSET)
        sender_account_type: OriginalCreditSenderDataSenderAccountType | Unset
        if isinstance(_sender_account_type, Unset):
            sender_account_type = UNSET
        else:
            sender_account_type = OriginalCreditSenderDataSenderAccountType(_sender_account_type)

        sender_address = d.pop("sender_address", UNSET)

        sender_city = d.pop("sender_city", UNSET)

        sender_country = d.pop("sender_country", UNSET)

        sender_name = d.pop("sender_name", UNSET)

        sender_reference_number = d.pop("sender_reference_number", UNSET)

        sender_state = d.pop("sender_state", UNSET)

        _transaction_purpose = d.pop("transaction_purpose", UNSET)
        transaction_purpose: OriginalCreditSenderDataTransactionPurpose | Unset
        if isinstance(_transaction_purpose, Unset):
            transaction_purpose = UNSET
        else:
            transaction_purpose = OriginalCreditSenderDataTransactionPurpose(_transaction_purpose)

        unique_transaction_reference_number = d.pop("unique_transaction_reference_number", UNSET)

        visa_transaction_purpose = d.pop("visa_transaction_purpose", UNSET)

        original_credit_sender_data = cls(
            funding_source=funding_source,
            deferred_hold_by=deferred_hold_by,
            fast_funds_enabled=fast_funds_enabled,
            sender_account_number=sender_account_number,
            sender_account_type=sender_account_type,
            sender_address=sender_address,
            sender_city=sender_city,
            sender_country=sender_country,
            sender_name=sender_name,
            sender_reference_number=sender_reference_number,
            sender_state=sender_state,
            transaction_purpose=transaction_purpose,
            unique_transaction_reference_number=unique_transaction_reference_number,
            visa_transaction_purpose=visa_transaction_purpose,
        )

        original_credit_sender_data.additional_properties = d
        return original_credit_sender_data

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
