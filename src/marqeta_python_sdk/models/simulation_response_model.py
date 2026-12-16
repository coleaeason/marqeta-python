from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.simulation_response_model_raw_iso_8583 import SimulationResponseModelRawIso8583
    from ..models.transaction_object import TransactionObject


T = TypeVar("T", bound="SimulationResponseModel")


@_attrs_define
class SimulationResponseModel:
    """
    Attributes:
        raw_iso8583 (SimulationResponseModelRawIso8583 | Unset):
        transaction (TransactionObject | Unset): Transactions are represented by the `transaction` object.
            The Marqeta platform creates a separate `transaction` object for each transaction message received from the card
            network.
            The attributes of a given `transaction` object depend on the transaction type.

            This section documents all fields that might be included in a `transaction` object.

            // This schema is used by InfoDev to generate API reference documentation.
            // File location in GitHub is: openapi/transactions/schemas/transaction_model.yaml
    """

    raw_iso8583: SimulationResponseModelRawIso8583 | Unset = UNSET
    transaction: TransactionObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        raw_iso8583: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw_iso8583, Unset):
            raw_iso8583 = self.raw_iso8583.to_dict()

        transaction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction, Unset):
            transaction = self.transaction.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if raw_iso8583 is not UNSET:
            field_dict["raw_iso8583"] = raw_iso8583
        if transaction is not UNSET:
            field_dict["transaction"] = transaction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulation_response_model_raw_iso_8583 import SimulationResponseModelRawIso8583
        from ..models.transaction_object import TransactionObject

        d = dict(src_dict)
        _raw_iso8583 = d.pop("raw_iso8583", UNSET)
        raw_iso8583: SimulationResponseModelRawIso8583 | Unset
        if isinstance(_raw_iso8583, Unset):
            raw_iso8583 = UNSET
        else:
            raw_iso8583 = SimulationResponseModelRawIso8583.from_dict(_raw_iso8583)

        _transaction = d.pop("transaction", UNSET)
        transaction: TransactionObject | Unset
        if isinstance(_transaction, Unset):
            transaction = UNSET
        else:
            transaction = TransactionObject.from_dict(_transaction)

        simulation_response_model = cls(
            raw_iso8583=raw_iso8583,
            transaction=transaction,
        )

        simulation_response_model.additional_properties = d
        return simulation_response_model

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
