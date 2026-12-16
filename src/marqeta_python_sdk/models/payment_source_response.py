from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_source_response_owner import PaymentSourceResponseOwner
from ..models.payment_source_response_source_type import PaymentSourceResponseSourceType
from ..models.payment_source_response_verification_status import PaymentSourceResponseVerificationStatus
from ..models.payment_source_status_enum import PaymentSourceStatusEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.payment_source_response_metadata import PaymentSourceResponseMetadata


T = TypeVar("T", bound="PaymentSourceResponse")


@_attrs_define
class PaymentSourceResponse:
    """Contains information about a payment source.

    Attributes:
        account_suffix (str | Unset): Last four digits of the payment source account number.
        account_token (str | Unset): Unique identifier of the credit account receiving the payment.
        bank_name (None | str | Unset): Name of the bank associated with the routing number.
        business_token (str | Unset): Unique identifier of the business making the payment.
        created_time (datetime.datetime | Unset): Date and time when the payment source was created on Marqeta's credit
            platform, in UTC.
        last_modified_time (datetime.datetime | Unset): Date and time when the payment source was last updated on
            Marqeta's credit platform, in UTC.
        metadata (PaymentSourceResponseMetadata | Unset): Optional key-value pairs for storing additional information
            about the payment source.
        name (str | Unset): Name of the individual or business who owns the payment source.
        owner (PaymentSourceResponseOwner | Unset): Type of payment source owner.
        routing_number (str | Unset): Routing number of the payment source.
        source_type (PaymentSourceResponseSourceType | Unset): Type of payment source.
        status (PaymentSourceStatusEnum | Unset): Current status of the payment source.
        token (str | Unset): Unique identifier of the payment source.
        user_token (str | Unset): Unique identifier of the user making the payment.
        verification_notes (str | Unset): Additional information on the verification (for example, an external
            verification identifier that's outside Marqeta's credit platform).
        verification_status (PaymentSourceResponseVerificationStatus | Unset): Status of the verification for the
            payment source.
    """

    account_suffix: str | Unset = UNSET
    account_token: str | Unset = UNSET
    bank_name: None | str | Unset = UNSET
    business_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    metadata: PaymentSourceResponseMetadata | Unset = UNSET
    name: str | Unset = UNSET
    owner: PaymentSourceResponseOwner | Unset = UNSET
    routing_number: str | Unset = UNSET
    source_type: PaymentSourceResponseSourceType | Unset = UNSET
    status: PaymentSourceStatusEnum | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    verification_notes: str | Unset = UNSET
    verification_status: PaymentSourceResponseVerificationStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_suffix = self.account_suffix

        account_token = self.account_token

        bank_name: None | str | Unset
        if isinstance(self.bank_name, Unset):
            bank_name = UNSET
        else:
            bank_name = self.bank_name

        business_token = self.business_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        name = self.name

        owner: str | Unset = UNSET
        if not isinstance(self.owner, Unset):
            owner = self.owner.value

        routing_number = self.routing_number

        source_type: str | Unset = UNSET
        if not isinstance(self.source_type, Unset):
            source_type = self.source_type.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        user_token = self.user_token

        verification_notes = self.verification_notes

        verification_status: str | Unset = UNSET
        if not isinstance(self.verification_status, Unset):
            verification_status = self.verification_status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_suffix is not UNSET:
            field_dict["account_suffix"] = account_suffix
        if account_token is not UNSET:
            field_dict["account_token"] = account_token
        if bank_name is not UNSET:
            field_dict["bank_name"] = bank_name
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if name is not UNSET:
            field_dict["name"] = name
        if owner is not UNSET:
            field_dict["owner"] = owner
        if routing_number is not UNSET:
            field_dict["routing_number"] = routing_number
        if source_type is not UNSET:
            field_dict["source_type"] = source_type
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token
        if verification_notes is not UNSET:
            field_dict["verification_notes"] = verification_notes
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_source_response_metadata import PaymentSourceResponseMetadata

        d = dict(src_dict)
        account_suffix = d.pop("account_suffix", UNSET)

        account_token = d.pop("account_token", UNSET)

        def _parse_bank_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_name = _parse_bank_name(d.pop("bank_name", UNSET))

        business_token = d.pop("business_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        _metadata = d.pop("metadata", UNSET)
        metadata: PaymentSourceResponseMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = PaymentSourceResponseMetadata.from_dict(_metadata)

        name = d.pop("name", UNSET)

        _owner = d.pop("owner", UNSET)
        owner: PaymentSourceResponseOwner | Unset
        if isinstance(_owner, Unset):
            owner = UNSET
        else:
            owner = PaymentSourceResponseOwner(_owner)

        routing_number = d.pop("routing_number", UNSET)

        _source_type = d.pop("source_type", UNSET)
        source_type: PaymentSourceResponseSourceType | Unset
        if isinstance(_source_type, Unset):
            source_type = UNSET
        else:
            source_type = PaymentSourceResponseSourceType(_source_type)

        _status = d.pop("status", UNSET)
        status: PaymentSourceStatusEnum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PaymentSourceStatusEnum(_status)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        verification_notes = d.pop("verification_notes", UNSET)

        _verification_status = d.pop("verification_status", UNSET)
        verification_status: PaymentSourceResponseVerificationStatus | Unset
        if isinstance(_verification_status, Unset):
            verification_status = UNSET
        else:
            verification_status = PaymentSourceResponseVerificationStatus(_verification_status)

        payment_source_response = cls(
            account_suffix=account_suffix,
            account_token=account_token,
            bank_name=bank_name,
            business_token=business_token,
            created_time=created_time,
            last_modified_time=last_modified_time,
            metadata=metadata,
            name=name,
            owner=owner,
            routing_number=routing_number,
            source_type=source_type,
            status=status,
            token=token,
            user_token=user_token,
            verification_notes=verification_notes,
            verification_status=verification_status,
        )

        payment_source_response.additional_properties = d
        return payment_source_response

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
