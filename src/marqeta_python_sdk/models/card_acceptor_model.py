from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CardAcceptorModel")


@_attrs_define
class CardAcceptorModel:
    """
    Attributes:
        address (str | Unset):
        business_registration_id (str | Unset):
        business_registration_id_type (str | Unset):
        city (str | Unset):
        country (str | Unset):
        customer_service_phone (str | Unset):
        ecommerce_security_level_indicator (str | Unset):
        geographic_coordinates (str | Unset):
        legal_business_name (str | Unset):
        mcc (str | Unset):
        name (str | Unset):
        partial_approval_capable (bool | Unset):  Default: False.
        phone (str | Unset):
        service_geographic_coordinates (str | Unset):
        state (str | Unset):
        url (str | Unset):
        zip_ (str | Unset):
    """

    address: str | Unset = UNSET
    business_registration_id: str | Unset = UNSET
    business_registration_id_type: str | Unset = UNSET
    city: str | Unset = UNSET
    country: str | Unset = UNSET
    customer_service_phone: str | Unset = UNSET
    ecommerce_security_level_indicator: str | Unset = UNSET
    geographic_coordinates: str | Unset = UNSET
    legal_business_name: str | Unset = UNSET
    mcc: str | Unset = UNSET
    name: str | Unset = UNSET
    partial_approval_capable: bool | Unset = False
    phone: str | Unset = UNSET
    service_geographic_coordinates: str | Unset = UNSET
    state: str | Unset = UNSET
    url: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        business_registration_id = self.business_registration_id

        business_registration_id_type = self.business_registration_id_type

        city = self.city

        country = self.country

        customer_service_phone = self.customer_service_phone

        ecommerce_security_level_indicator = self.ecommerce_security_level_indicator

        geographic_coordinates = self.geographic_coordinates

        legal_business_name = self.legal_business_name

        mcc = self.mcc

        name = self.name

        partial_approval_capable = self.partial_approval_capable

        phone = self.phone

        service_geographic_coordinates = self.service_geographic_coordinates

        state = self.state

        url = self.url

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if business_registration_id is not UNSET:
            field_dict["business_registration_id"] = business_registration_id
        if business_registration_id_type is not UNSET:
            field_dict["business_registration_id_type"] = business_registration_id_type
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if customer_service_phone is not UNSET:
            field_dict["customer_service_phone"] = customer_service_phone
        if ecommerce_security_level_indicator is not UNSET:
            field_dict["ecommerce_security_level_indicator"] = ecommerce_security_level_indicator
        if geographic_coordinates is not UNSET:
            field_dict["geographic_coordinates"] = geographic_coordinates
        if legal_business_name is not UNSET:
            field_dict["legal_business_name"] = legal_business_name
        if mcc is not UNSET:
            field_dict["mcc"] = mcc
        if name is not UNSET:
            field_dict["name"] = name
        if partial_approval_capable is not UNSET:
            field_dict["partial_approval_capable"] = partial_approval_capable
        if phone is not UNSET:
            field_dict["phone"] = phone
        if service_geographic_coordinates is not UNSET:
            field_dict["service_geographic_coordinates"] = service_geographic_coordinates
        if state is not UNSET:
            field_dict["state"] = state
        if url is not UNSET:
            field_dict["url"] = url
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address", UNSET)

        business_registration_id = d.pop("business_registration_id", UNSET)

        business_registration_id_type = d.pop("business_registration_id_type", UNSET)

        city = d.pop("city", UNSET)

        country = d.pop("country", UNSET)

        customer_service_phone = d.pop("customer_service_phone", UNSET)

        ecommerce_security_level_indicator = d.pop("ecommerce_security_level_indicator", UNSET)

        geographic_coordinates = d.pop("geographic_coordinates", UNSET)

        legal_business_name = d.pop("legal_business_name", UNSET)

        mcc = d.pop("mcc", UNSET)

        name = d.pop("name", UNSET)

        partial_approval_capable = d.pop("partial_approval_capable", UNSET)

        phone = d.pop("phone", UNSET)

        service_geographic_coordinates = d.pop("service_geographic_coordinates", UNSET)

        state = d.pop("state", UNSET)

        url = d.pop("url", UNSET)

        zip_ = d.pop("zip", UNSET)

        card_acceptor_model = cls(
            address=address,
            business_registration_id=business_registration_id,
            business_registration_id_type=business_registration_id_type,
            city=city,
            country=country,
            customer_service_phone=customer_service_phone,
            ecommerce_security_level_indicator=ecommerce_security_level_indicator,
            geographic_coordinates=geographic_coordinates,
            legal_business_name=legal_business_name,
            mcc=mcc,
            name=name,
            partial_approval_capable=partial_approval_capable,
            phone=phone,
            service_geographic_coordinates=service_geographic_coordinates,
            state=state,
            url=url,
            zip_=zip_,
        )

        card_acceptor_model.additional_properties = d
        return card_acceptor_model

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
