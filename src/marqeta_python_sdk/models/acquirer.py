from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Acquirer")


@_attrs_define
class Acquirer:
    """Contains information about the merchant's financial institution.

    Attributes:
        city (str | Unset): City of the merchant's financial institution.
            This field appears only in account funding and original credit transactions.
        country_code (str | Unset): Country code of the merchant's financial institution.
            This field appears only in account funding and original credit transactions.
        institution_country (str | Unset): Country code of the merchant's financial institution.
        institution_id_code (str | Unset): Identifier code of the merchant's financial institution.
        merchant_street_address (str | Unset): Street address of the merchant.
            This field appears only in account funding and original credit transactions.
        name (str | Unset): Name of the merchant's financial institution.
            This field appears only in account funding and original credit transactions.
        network_international_id (str | Unset): International network identifier.
        postal_code (str | Unset): Postal code of the merchant's financial institution.
            This field appears only in account funding and original credit transactions.
        retrieval_reference_number (str | Unset): Retrieval reference number of the merchant's financial institution.
        state (str | Unset): State where the merchant's financial institution is located.
            This field appears only in account funding and original credit transactions.
        street_address (str | Unset):
        system_trace_audit_number (str | Unset): System trace audit number of the merchant's financial institution.
    """

    city: str | Unset = UNSET
    country_code: str | Unset = UNSET
    institution_country: str | Unset = UNSET
    institution_id_code: str | Unset = UNSET
    merchant_street_address: str | Unset = UNSET
    name: str | Unset = UNSET
    network_international_id: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    retrieval_reference_number: str | Unset = UNSET
    state: str | Unset = UNSET
    street_address: str | Unset = UNSET
    system_trace_audit_number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        city = self.city

        country_code = self.country_code

        institution_country = self.institution_country

        institution_id_code = self.institution_id_code

        merchant_street_address = self.merchant_street_address

        name = self.name

        network_international_id = self.network_international_id

        postal_code = self.postal_code

        retrieval_reference_number = self.retrieval_reference_number

        state = self.state

        street_address = self.street_address

        system_trace_audit_number = self.system_trace_audit_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if city is not UNSET:
            field_dict["city"] = city
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if institution_country is not UNSET:
            field_dict["institution_country"] = institution_country
        if institution_id_code is not UNSET:
            field_dict["institution_id_code"] = institution_id_code
        if merchant_street_address is not UNSET:
            field_dict["merchant_street_address"] = merchant_street_address
        if name is not UNSET:
            field_dict["name"] = name
        if network_international_id is not UNSET:
            field_dict["network_international_id"] = network_international_id
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if retrieval_reference_number is not UNSET:
            field_dict["retrieval_reference_number"] = retrieval_reference_number
        if state is not UNSET:
            field_dict["state"] = state
        if street_address is not UNSET:
            field_dict["street_address"] = street_address
        if system_trace_audit_number is not UNSET:
            field_dict["system_trace_audit_number"] = system_trace_audit_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        city = d.pop("city", UNSET)

        country_code = d.pop("country_code", UNSET)

        institution_country = d.pop("institution_country", UNSET)

        institution_id_code = d.pop("institution_id_code", UNSET)

        merchant_street_address = d.pop("merchant_street_address", UNSET)

        name = d.pop("name", UNSET)

        network_international_id = d.pop("network_international_id", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        retrieval_reference_number = d.pop("retrieval_reference_number", UNSET)

        state = d.pop("state", UNSET)

        street_address = d.pop("street_address", UNSET)

        system_trace_audit_number = d.pop("system_trace_audit_number", UNSET)

        acquirer = cls(
            city=city,
            country_code=country_code,
            institution_country=institution_country,
            institution_id_code=institution_id_code,
            merchant_street_address=merchant_street_address,
            name=name,
            network_international_id=network_international_id,
            postal_code=postal_code,
            retrieval_reference_number=retrieval_reference_number,
            state=state,
            street_address=street_address,
            system_trace_audit_number=system_trace_audit_number,
        )

        acquirer.additional_properties = d
        return acquirer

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
