from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cardholder_address_response import CardholderAddressResponse
    from ..models.funding_source_model import FundingSourceModel
    from ..models.gateway_log_model import GatewayLogModel


T = TypeVar("T", bound="Funding")


@_attrs_define
class Funding:
    """Contains funding information for the transaction, including funding amount, type, and time.

    Attributes:
        source (FundingSourceModel): Contains funding source information for the transaction, including the funding type
            and time.
        amount (float | Unset): Amount of funds loaded into the GPA.
        gateway_log (GatewayLogModel | Unset): Contains information from the JIT Funding gateway in response to a
            funding request.
        source_address (CardholderAddressResponse | Unset): Contains information about the billing address of the
            funding source.
    """

    source: FundingSourceModel
    amount: float | Unset = UNSET
    gateway_log: GatewayLogModel | Unset = UNSET
    source_address: CardholderAddressResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source.to_dict()

        amount = self.amount

        gateway_log: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gateway_log, Unset):
            gateway_log = self.gateway_log.to_dict()

        source_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_address, Unset):
            source_address = self.source_address.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if gateway_log is not UNSET:
            field_dict["gateway_log"] = gateway_log
        if source_address is not UNSET:
            field_dict["source_address"] = source_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cardholder_address_response import CardholderAddressResponse
        from ..models.funding_source_model import FundingSourceModel
        from ..models.gateway_log_model import GatewayLogModel

        d = dict(src_dict)
        source = FundingSourceModel.from_dict(d.pop("source"))

        amount = d.pop("amount", UNSET)

        _gateway_log = d.pop("gateway_log", UNSET)
        gateway_log: GatewayLogModel | Unset
        if isinstance(_gateway_log, Unset):
            gateway_log = UNSET
        else:
            gateway_log = GatewayLogModel.from_dict(_gateway_log)

        _source_address = d.pop("source_address", UNSET)
        source_address: CardholderAddressResponse | Unset
        if isinstance(_source_address, Unset):
            source_address = UNSET
        else:
            source_address = CardholderAddressResponse.from_dict(_source_address)

        funding = cls(
            source=source,
            amount=amount,
            gateway_log=gateway_log,
            source_address=source_address,
        )

        funding.additional_properties = d
        return funding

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
