from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_source_create_req_owner import PaymentSourceCreateReqOwner
from ..models.payment_source_create_req_source_type import PaymentSourceCreateReqSourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.payment_source_create_req_metadata import PaymentSourceCreateReqMetadata


T = TypeVar("T", bound="PaymentSourceCreateReq")


@_attrs_define
class PaymentSourceCreateReq:
    """Contains information about a payment source.

    Attributes:
        account_number (str): Account number of the payment source. For Secured Card, this is the secured card account
            number.
        account_token (str): Unique identifier of the credit account receiving the payment.
        name (str): Name of the individual or business who owns the payment source.
        source_type (PaymentSourceCreateReqSourceType): Type of payment source.
        verification_override (bool): Whether to override the verification process.
        bank_name (None | str | Unset): Name of the bank associated with the routing number.
        business_token (str | Unset): Unique identifier of the business making the payment.
        metadata (PaymentSourceCreateReqMetadata | Unset): Optional key-value pairs for storing additional information
            about the payment source.
        owner (PaymentSourceCreateReqOwner | Unset): Type of payment source owner.
        routing_number (str | Unset): Routing number of the payment source.
            This field is only optional when the value for `source_type` is `SECURED_ACCOUNT_FUND`.
        token (str | Unset): Unique identifier of the payment source.
        user_token (str | Unset): Unique identifier of the user making the payment.
        verification_notes (str | Unset): Additional information on the verification.
    """

    account_number: str
    account_token: str
    name: str
    source_type: PaymentSourceCreateReqSourceType
    verification_override: bool
    bank_name: None | str | Unset = UNSET
    business_token: str | Unset = UNSET
    metadata: PaymentSourceCreateReqMetadata | Unset = UNSET
    owner: PaymentSourceCreateReqOwner | Unset = UNSET
    routing_number: str | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    verification_notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        account_token = self.account_token

        name = self.name

        source_type = self.source_type.value

        verification_override = self.verification_override

        bank_name: None | str | Unset
        if isinstance(self.bank_name, Unset):
            bank_name = UNSET
        else:
            bank_name = self.bank_name

        business_token = self.business_token

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        owner: str | Unset = UNSET
        if not isinstance(self.owner, Unset):
            owner = self.owner.value

        routing_number = self.routing_number

        token = self.token

        user_token = self.user_token

        verification_notes = self.verification_notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_number": account_number,
                "account_token": account_token,
                "name": name,
                "source_type": source_type,
                "verification_override": verification_override,
            }
        )
        if bank_name is not UNSET:
            field_dict["bank_name"] = bank_name
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if owner is not UNSET:
            field_dict["owner"] = owner
        if routing_number is not UNSET:
            field_dict["routing_number"] = routing_number
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token
        if verification_notes is not UNSET:
            field_dict["verification_notes"] = verification_notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_source_create_req_metadata import PaymentSourceCreateReqMetadata

        d = dict(src_dict)
        account_number = d.pop("account_number")

        account_token = d.pop("account_token")

        name = d.pop("name")

        source_type = PaymentSourceCreateReqSourceType(d.pop("source_type"))

        verification_override = d.pop("verification_override")

        def _parse_bank_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_name = _parse_bank_name(d.pop("bank_name", UNSET))

        business_token = d.pop("business_token", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: PaymentSourceCreateReqMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = PaymentSourceCreateReqMetadata.from_dict(_metadata)

        _owner = d.pop("owner", UNSET)
        owner: PaymentSourceCreateReqOwner | Unset
        if isinstance(_owner, Unset):
            owner = UNSET
        else:
            owner = PaymentSourceCreateReqOwner(_owner)

        routing_number = d.pop("routing_number", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        verification_notes = d.pop("verification_notes", UNSET)

        payment_source_create_req = cls(
            account_number=account_number,
            account_token=account_token,
            name=name,
            source_type=source_type,
            verification_override=verification_override,
            bank_name=bank_name,
            business_token=business_token,
            metadata=metadata,
            owner=owner,
            routing_number=routing_number,
            token=token,
            user_token=user_token,
            verification_notes=verification_notes,
        )

        payment_source_create_req.additional_properties = d
        return payment_source_create_req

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
