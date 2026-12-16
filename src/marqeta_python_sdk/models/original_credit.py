from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.original_credit_deferred_hold_by import OriginalCreditDeferredHoldBy
from ..models.original_credit_entry_device_type import OriginalCreditEntryDeviceType
from ..models.original_credit_funding_source import OriginalCreditFundingSource
from ..models.original_credit_sender_account_type import OriginalCreditSenderAccountType
from ..models.original_credit_transaction_type import OriginalCreditTransactionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="OriginalCredit")


@_attrs_define
class OriginalCredit:
    """Contains information about an original credit transaction (OCT), which enables the cardholder to receive funds on
    the specified card from an external source via the card network.

        Attributes:
            deferred_hold_by (OriginalCreditDeferredHoldBy | Unset):
            entry_device_type (OriginalCreditEntryDeviceType | Unset):
            fast_funds_enabled (bool | Unset): Indicates that Fast Funds are enabled for dual-message original credit
                transactions.
                If the value of this field is `true`, you must make the funds available to your cardholder within 30 minutes of
                the transaction.
            funding_source (OriginalCreditFundingSource | Unset): Sender's account from which the OCT draws funds.
            reference_id (str | Unset):
            screening_score (str | Unset): Sanctions screening score to assist with meeting Anti-Money Laundering (AML)
                obligations.

                Higher scores indicate that the sender's data more closely resembles an entry on the regulatory watchlist.

                A value of 999 means that no screening score is available.
            sender_account_number (str | Unset):
            sender_account_type (OriginalCreditSenderAccountType | Unset): The type of account from which the OCT draws
                funds.
            sender_address (str | Unset): Sender's street address.
            sender_city (str | Unset): Sender's city.
            sender_country (str | Unset): Sender's country.
            sender_date_of_birth (str | Unset):
            sender_name (str | Unset): Full name of the sender.
            sender_postal_code (str | Unset):
            sender_state (str | Unset): Sender's state.
            transaction_purpose (str | Unset): The purpose of the original credit transaction.
            transaction_type (OriginalCreditTransactionType | Unset): Type of original credit transaction.
    """

    deferred_hold_by: OriginalCreditDeferredHoldBy | Unset = UNSET
    entry_device_type: OriginalCreditEntryDeviceType | Unset = UNSET
    fast_funds_enabled: bool | Unset = UNSET
    funding_source: OriginalCreditFundingSource | Unset = UNSET
    reference_id: str | Unset = UNSET
    screening_score: str | Unset = UNSET
    sender_account_number: str | Unset = UNSET
    sender_account_type: OriginalCreditSenderAccountType | Unset = UNSET
    sender_address: str | Unset = UNSET
    sender_city: str | Unset = UNSET
    sender_country: str | Unset = UNSET
    sender_date_of_birth: str | Unset = UNSET
    sender_name: str | Unset = UNSET
    sender_postal_code: str | Unset = UNSET
    sender_state: str | Unset = UNSET
    transaction_purpose: str | Unset = UNSET
    transaction_type: OriginalCreditTransactionType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deferred_hold_by: str | Unset = UNSET
        if not isinstance(self.deferred_hold_by, Unset):
            deferred_hold_by = self.deferred_hold_by.value

        entry_device_type: str | Unset = UNSET
        if not isinstance(self.entry_device_type, Unset):
            entry_device_type = self.entry_device_type.value

        fast_funds_enabled = self.fast_funds_enabled

        funding_source: str | Unset = UNSET
        if not isinstance(self.funding_source, Unset):
            funding_source = self.funding_source.value

        reference_id = self.reference_id

        screening_score = self.screening_score

        sender_account_number = self.sender_account_number

        sender_account_type: str | Unset = UNSET
        if not isinstance(self.sender_account_type, Unset):
            sender_account_type = self.sender_account_type.value

        sender_address = self.sender_address

        sender_city = self.sender_city

        sender_country = self.sender_country

        sender_date_of_birth = self.sender_date_of_birth

        sender_name = self.sender_name

        sender_postal_code = self.sender_postal_code

        sender_state = self.sender_state

        transaction_purpose = self.transaction_purpose

        transaction_type: str | Unset = UNSET
        if not isinstance(self.transaction_type, Unset):
            transaction_type = self.transaction_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if deferred_hold_by is not UNSET:
            field_dict["deferred_hold_by"] = deferred_hold_by
        if entry_device_type is not UNSET:
            field_dict["entry_device_type"] = entry_device_type
        if fast_funds_enabled is not UNSET:
            field_dict["fast_funds_enabled"] = fast_funds_enabled
        if funding_source is not UNSET:
            field_dict["funding_source"] = funding_source
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if screening_score is not UNSET:
            field_dict["screening_score"] = screening_score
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
        if sender_date_of_birth is not UNSET:
            field_dict["sender_date_of_birth"] = sender_date_of_birth
        if sender_name is not UNSET:
            field_dict["sender_name"] = sender_name
        if sender_postal_code is not UNSET:
            field_dict["sender_postal_code"] = sender_postal_code
        if sender_state is not UNSET:
            field_dict["sender_state"] = sender_state
        if transaction_purpose is not UNSET:
            field_dict["transaction_purpose"] = transaction_purpose
        if transaction_type is not UNSET:
            field_dict["transaction_type"] = transaction_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _deferred_hold_by = d.pop("deferred_hold_by", UNSET)
        deferred_hold_by: OriginalCreditDeferredHoldBy | Unset
        if isinstance(_deferred_hold_by, Unset):
            deferred_hold_by = UNSET
        else:
            deferred_hold_by = OriginalCreditDeferredHoldBy(_deferred_hold_by)

        _entry_device_type = d.pop("entry_device_type", UNSET)
        entry_device_type: OriginalCreditEntryDeviceType | Unset
        if isinstance(_entry_device_type, Unset):
            entry_device_type = UNSET
        else:
            entry_device_type = OriginalCreditEntryDeviceType(_entry_device_type)

        fast_funds_enabled = d.pop("fast_funds_enabled", UNSET)

        _funding_source = d.pop("funding_source", UNSET)
        funding_source: OriginalCreditFundingSource | Unset
        if isinstance(_funding_source, Unset):
            funding_source = UNSET
        else:
            funding_source = OriginalCreditFundingSource(_funding_source)

        reference_id = d.pop("reference_id", UNSET)

        screening_score = d.pop("screening_score", UNSET)

        sender_account_number = d.pop("sender_account_number", UNSET)

        _sender_account_type = d.pop("sender_account_type", UNSET)
        sender_account_type: OriginalCreditSenderAccountType | Unset
        if isinstance(_sender_account_type, Unset):
            sender_account_type = UNSET
        else:
            sender_account_type = OriginalCreditSenderAccountType(_sender_account_type)

        sender_address = d.pop("sender_address", UNSET)

        sender_city = d.pop("sender_city", UNSET)

        sender_country = d.pop("sender_country", UNSET)

        sender_date_of_birth = d.pop("sender_date_of_birth", UNSET)

        sender_name = d.pop("sender_name", UNSET)

        sender_postal_code = d.pop("sender_postal_code", UNSET)

        sender_state = d.pop("sender_state", UNSET)

        transaction_purpose = d.pop("transaction_purpose", UNSET)

        _transaction_type = d.pop("transaction_type", UNSET)
        transaction_type: OriginalCreditTransactionType | Unset
        if isinstance(_transaction_type, Unset):
            transaction_type = UNSET
        else:
            transaction_type = OriginalCreditTransactionType(_transaction_type)

        original_credit = cls(
            deferred_hold_by=deferred_hold_by,
            entry_device_type=entry_device_type,
            fast_funds_enabled=fast_funds_enabled,
            funding_source=funding_source,
            reference_id=reference_id,
            screening_score=screening_score,
            sender_account_number=sender_account_number,
            sender_account_type=sender_account_type,
            sender_address=sender_address,
            sender_city=sender_city,
            sender_country=sender_country,
            sender_date_of_birth=sender_date_of_birth,
            sender_name=sender_name,
            sender_postal_code=sender_postal_code,
            sender_state=sender_state,
            transaction_purpose=transaction_purpose,
            transaction_type=transaction_type,
        )

        original_credit.additional_properties = d
        return original_credit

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
