from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkMetadata")


@_attrs_define
class NetworkMetadata:
    """Contains network-related metadata for the transaction, including details about the card program and the card
    product.
    Returned if provided by the card network

        Attributes:
            account_identification_1 (str | Unset):
            incoming_response_code (str | Unset): Network response code, as provided by the card network.

                For example, Visa response code `59` indicates suspected fraud.
            message_reason_code (str | Unset):
            network_funding_txn_type (str | Unset): Transaction type indicator provided by the card network for original
                credit and account funding transactions.
            outgoing_response_code (str | Unset): Network response code, as provided by Marqeta.

                For example, Visa response code `59` indicates suspected fraud.
            product_id (str | Unset): Product identification value assigned by the card network to each card product.
                Can be used to track card-level activity by individual account number for premium card products.
            program_id (str | Unset): Program identification number used with `product_id` that identifies the programs
                associated with a card within a program registered by the issuer with the card network.
            spend_qualifier (str | Unset): Indicates whether or not the base spend-assessment threshold defined by the card
                network has been met.
            surcharge_free_atm_network (str | Unset): Name of the surcharge-free ATM network used to complete the
                transaction.
            terminal_verification_results (str | Unset):
    """

    account_identification_1: str | Unset = UNSET
    incoming_response_code: str | Unset = UNSET
    message_reason_code: str | Unset = UNSET
    network_funding_txn_type: str | Unset = UNSET
    outgoing_response_code: str | Unset = UNSET
    product_id: str | Unset = UNSET
    program_id: str | Unset = UNSET
    spend_qualifier: str | Unset = UNSET
    surcharge_free_atm_network: str | Unset = UNSET
    terminal_verification_results: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_identification_1 = self.account_identification_1

        incoming_response_code = self.incoming_response_code

        message_reason_code = self.message_reason_code

        network_funding_txn_type = self.network_funding_txn_type

        outgoing_response_code = self.outgoing_response_code

        product_id = self.product_id

        program_id = self.program_id

        spend_qualifier = self.spend_qualifier

        surcharge_free_atm_network = self.surcharge_free_atm_network

        terminal_verification_results = self.terminal_verification_results

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_identification_1 is not UNSET:
            field_dict["account_identification_1"] = account_identification_1
        if incoming_response_code is not UNSET:
            field_dict["incoming_response_code"] = incoming_response_code
        if message_reason_code is not UNSET:
            field_dict["message_reason_code"] = message_reason_code
        if network_funding_txn_type is not UNSET:
            field_dict["network_funding_txn_type"] = network_funding_txn_type
        if outgoing_response_code is not UNSET:
            field_dict["outgoing_response_code"] = outgoing_response_code
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if program_id is not UNSET:
            field_dict["program_id"] = program_id
        if spend_qualifier is not UNSET:
            field_dict["spend_qualifier"] = spend_qualifier
        if surcharge_free_atm_network is not UNSET:
            field_dict["surcharge_free_atm_network"] = surcharge_free_atm_network
        if terminal_verification_results is not UNSET:
            field_dict["terminal_verification_results"] = terminal_verification_results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_identification_1 = d.pop("account_identification_1", UNSET)

        incoming_response_code = d.pop("incoming_response_code", UNSET)

        message_reason_code = d.pop("message_reason_code", UNSET)

        network_funding_txn_type = d.pop("network_funding_txn_type", UNSET)

        outgoing_response_code = d.pop("outgoing_response_code", UNSET)

        product_id = d.pop("product_id", UNSET)

        program_id = d.pop("program_id", UNSET)

        spend_qualifier = d.pop("spend_qualifier", UNSET)

        surcharge_free_atm_network = d.pop("surcharge_free_atm_network", UNSET)

        terminal_verification_results = d.pop("terminal_verification_results", UNSET)

        network_metadata = cls(
            account_identification_1=account_identification_1,
            incoming_response_code=incoming_response_code,
            message_reason_code=message_reason_code,
            network_funding_txn_type=network_funding_txn_type,
            outgoing_response_code=outgoing_response_code,
            product_id=product_id,
            program_id=program_id,
            spend_qualifier=spend_qualifier,
            surcharge_free_atm_network=surcharge_free_atm_network,
            terminal_verification_results=terminal_verification_results,
        )

        network_metadata.additional_properties = d
        return network_metadata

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
