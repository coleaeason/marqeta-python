from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_funding_entry_device_type import AccountFundingEntryDeviceType
from ..models.account_funding_funding_source import AccountFundingFundingSource
from ..models.account_funding_receiver_account_type import AccountFundingReceiverAccountType
from ..models.account_funding_transaction_type import AccountFundingTransactionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountFunding")


@_attrs_define
class AccountFunding:
    """Contains details about account funding transactions.
    Account funding transactions move money into a cardholder's general purpose account (GPA).

        Attributes:
            entry_device_type (AccountFundingEntryDeviceType | Unset):
            funding_source (AccountFundingFundingSource | Unset): Specifies the type of account from which the transaction
                was funded.
            receiver_account_type (AccountFundingReceiverAccountType | Unset): Specifies the type of account receiving the
                funding.
            receiver_name (str | Unset): Specifies the name of the account holder receiving the funding.
            reference_id (str | Unset):
            screening_score (str | Unset): Sanctions screening score to assist with meeting Anti-Money Laundering (AML)
                obligations.

                Higher scores indicate that the sender's data more closely resembles an entry on the regulatory watchlist.

                A value of 999 means no score was available.
            sender_account_number (str | Unset): Account number of the sender funding the transaction.
            sender_address (str | Unset): Street address of the sender funding the transaction.
            sender_city (str | Unset): City of the sender funding the transaction.
            sender_country (str | Unset): Country of the sender funding the transaction.
            sender_date_of_birth (str | Unset):
            sender_name (str | Unset): Name of the sender funding the transaction.
            sender_postal_code (str | Unset):
            sender_state (str | Unset): State or province of the sender funding the transaction.
            transaction_purpose (str | Unset): Describes the purpose of the account funding transaction.
            transaction_type (AccountFundingTransactionType | Unset): Specifies the account funding transaction type.
    """

    entry_device_type: AccountFundingEntryDeviceType | Unset = UNSET
    funding_source: AccountFundingFundingSource | Unset = UNSET
    receiver_account_type: AccountFundingReceiverAccountType | Unset = UNSET
    receiver_name: str | Unset = UNSET
    reference_id: str | Unset = UNSET
    screening_score: str | Unset = UNSET
    sender_account_number: str | Unset = UNSET
    sender_address: str | Unset = UNSET
    sender_city: str | Unset = UNSET
    sender_country: str | Unset = UNSET
    sender_date_of_birth: str | Unset = UNSET
    sender_name: str | Unset = UNSET
    sender_postal_code: str | Unset = UNSET
    sender_state: str | Unset = UNSET
    transaction_purpose: str | Unset = UNSET
    transaction_type: AccountFundingTransactionType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entry_device_type: str | Unset = UNSET
        if not isinstance(self.entry_device_type, Unset):
            entry_device_type = self.entry_device_type.value

        funding_source: str | Unset = UNSET
        if not isinstance(self.funding_source, Unset):
            funding_source = self.funding_source.value

        receiver_account_type: str | Unset = UNSET
        if not isinstance(self.receiver_account_type, Unset):
            receiver_account_type = self.receiver_account_type.value

        receiver_name = self.receiver_name

        reference_id = self.reference_id

        screening_score = self.screening_score

        sender_account_number = self.sender_account_number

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
        if entry_device_type is not UNSET:
            field_dict["entry_device_type"] = entry_device_type
        if funding_source is not UNSET:
            field_dict["funding_source"] = funding_source
        if receiver_account_type is not UNSET:
            field_dict["receiver_account_type"] = receiver_account_type
        if receiver_name is not UNSET:
            field_dict["receiver_name"] = receiver_name
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if screening_score is not UNSET:
            field_dict["screening_score"] = screening_score
        if sender_account_number is not UNSET:
            field_dict["sender_account_number"] = sender_account_number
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
        _entry_device_type = d.pop("entry_device_type", UNSET)
        entry_device_type: AccountFundingEntryDeviceType | Unset
        if isinstance(_entry_device_type, Unset):
            entry_device_type = UNSET
        else:
            entry_device_type = AccountFundingEntryDeviceType(_entry_device_type)

        _funding_source = d.pop("funding_source", UNSET)
        funding_source: AccountFundingFundingSource | Unset
        if isinstance(_funding_source, Unset):
            funding_source = UNSET
        else:
            funding_source = AccountFundingFundingSource(_funding_source)

        _receiver_account_type = d.pop("receiver_account_type", UNSET)
        receiver_account_type: AccountFundingReceiverAccountType | Unset
        if isinstance(_receiver_account_type, Unset):
            receiver_account_type = UNSET
        else:
            receiver_account_type = AccountFundingReceiverAccountType(_receiver_account_type)

        receiver_name = d.pop("receiver_name", UNSET)

        reference_id = d.pop("reference_id", UNSET)

        screening_score = d.pop("screening_score", UNSET)

        sender_account_number = d.pop("sender_account_number", UNSET)

        sender_address = d.pop("sender_address", UNSET)

        sender_city = d.pop("sender_city", UNSET)

        sender_country = d.pop("sender_country", UNSET)

        sender_date_of_birth = d.pop("sender_date_of_birth", UNSET)

        sender_name = d.pop("sender_name", UNSET)

        sender_postal_code = d.pop("sender_postal_code", UNSET)

        sender_state = d.pop("sender_state", UNSET)

        transaction_purpose = d.pop("transaction_purpose", UNSET)

        _transaction_type = d.pop("transaction_type", UNSET)
        transaction_type: AccountFundingTransactionType | Unset
        if isinstance(_transaction_type, Unset):
            transaction_type = UNSET
        else:
            transaction_type = AccountFundingTransactionType(_transaction_type)

        account_funding = cls(
            entry_device_type=entry_device_type,
            funding_source=funding_source,
            receiver_account_type=receiver_account_type,
            receiver_name=receiver_name,
            reference_id=reference_id,
            screening_score=screening_score,
            sender_account_number=sender_account_number,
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

        account_funding.additional_properties = d
        return account_funding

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
