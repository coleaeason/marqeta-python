from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transaction_card_acceptor_business_registration_id_type import (
    TransactionCardAcceptorBusinessRegistrationIdType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.terminal_model import TerminalModel


T = TypeVar("T", bound="TransactionCardAcceptor")


@_attrs_define
class TransactionCardAcceptor:
    """Contains information about the merchant.

    Attributes:
        address (str | Unset): Card acceptor's address.
            May be returned if the request uses Transaction Model v1 of the Marqeta Core API.
            Not returned for Transaction Model v2 requests.
        business_registration_id (str | Unset): Business registration identifier, as provided by the Visa card network.
        business_registration_id_type (TransactionCardAcceptorBusinessRegistrationIdType | Unset): Business registration
            identifier type, as provided by the Visa card network.
        city (str | Unset): Card acceptor's city.
        country_code (str | Unset): Card acceptor's country code.
            May be returned if the request uses Transaction Model v2 of the Marqeta Core API.
            Not returned for Transaction Model v1 requests.
        country_of_origin (str | Unset): The merchant's country of origin.

            A merchant's country of origin can be different from the country in which the merchant is located.
            For example, embassies are physically located in countries that are not their country of origin: a Mexican
            embassy might be physically located in Singapore, but the country of origin is Mexico.

            This field is included when the cardholder conducts a transaction with a government-controlled merchant using a
            Marqeta-issued card.
        customer_service_phone (str | Unset):
        geographic_coordinates (str | Unset): For Mastercard only.
            Geographic coordinates of the card acceptor in `latitudeE7,longitudeE7` format.
        independent_sales_organization_id (str | Unset):
        legal_business_name (str | Unset): Legal business name, as provided by the Visa card network.
        mcc (str | Unset): Merchant category code (MCC).
        mcc_groups (list[str] | Unset): An array of `mcc_groups`.
        merchant_tax_id (str | Unset):
        merchant_vat_registration_id (str | Unset): The VAT registration identifier of the merchant.
        mid (str | Unset): The merchant identifier.
        name (str | Unset): Card acceptor's name.
        network_assigned_id (str | Unset): Identifier assigned by the card network.
        network_mid (str | Unset): The merchant identifier on the card network.
        payment_facilitator_id (str | Unset):
        payment_facilitator_name (str | Unset): The name of the payment facilitator, including the sub-merchant
            identifier, of an original credit transaction.
            This field is returned when a payment facilitator participates in the transaction.
        phone (str | Unset):
        poi (TerminalModel | Unset): Contains information about the point of sale, including details on how the card was
            presented.

            Returned if provided by the card network, and the request uses Transaction Model v1 of the Marqeta Core API.
            Not returned for Transaction Model v2 requests.
        postal_code (str | Unset): Card acceptor's postal code.
        service_geographic_coordinates (str | Unset): For Mastercard only.
            Geographic coordinates of the service provider in `latitudeE7,longitudeE7` format.
        special_merchant_id (str | Unset):
        state (str | Unset): State, provincial, territorial, or federal abbreviation (`CA` for California or `CAN` for
            Canada, for example).

            For the complete list, see <</core-api/kyc-
            verification#_valid_state_provincial_territorial_and_federal_abbreviations, Valid state, provincial,
            territorial, and federal abbreviations>>.

            *Note*: Non-US merchants may return more than 2 char for this field.
        sub_merchant_id (str | Unset):
        transfer_service_provider_name (str | Unset): The name of the transfer service provider of a money transfer
            original credit transaction.
            This field is included when a transfer service provider participates in the transaction.
        url (str | Unset):
    """

    address: str | Unset = UNSET
    business_registration_id: str | Unset = UNSET
    business_registration_id_type: TransactionCardAcceptorBusinessRegistrationIdType | Unset = UNSET
    city: str | Unset = UNSET
    country_code: str | Unset = UNSET
    country_of_origin: str | Unset = UNSET
    customer_service_phone: str | Unset = UNSET
    geographic_coordinates: str | Unset = UNSET
    independent_sales_organization_id: str | Unset = UNSET
    legal_business_name: str | Unset = UNSET
    mcc: str | Unset = UNSET
    mcc_groups: list[str] | Unset = UNSET
    merchant_tax_id: str | Unset = UNSET
    merchant_vat_registration_id: str | Unset = UNSET
    mid: str | Unset = UNSET
    name: str | Unset = UNSET
    network_assigned_id: str | Unset = UNSET
    network_mid: str | Unset = UNSET
    payment_facilitator_id: str | Unset = UNSET
    payment_facilitator_name: str | Unset = UNSET
    phone: str | Unset = UNSET
    poi: TerminalModel | Unset = UNSET
    postal_code: str | Unset = UNSET
    service_geographic_coordinates: str | Unset = UNSET
    special_merchant_id: str | Unset = UNSET
    state: str | Unset = UNSET
    sub_merchant_id: str | Unset = UNSET
    transfer_service_provider_name: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        business_registration_id = self.business_registration_id

        business_registration_id_type: str | Unset = UNSET
        if not isinstance(self.business_registration_id_type, Unset):
            business_registration_id_type = self.business_registration_id_type.value

        city = self.city

        country_code = self.country_code

        country_of_origin = self.country_of_origin

        customer_service_phone = self.customer_service_phone

        geographic_coordinates = self.geographic_coordinates

        independent_sales_organization_id = self.independent_sales_organization_id

        legal_business_name = self.legal_business_name

        mcc = self.mcc

        mcc_groups: list[str] | Unset = UNSET
        if not isinstance(self.mcc_groups, Unset):
            mcc_groups = self.mcc_groups

        merchant_tax_id = self.merchant_tax_id

        merchant_vat_registration_id = self.merchant_vat_registration_id

        mid = self.mid

        name = self.name

        network_assigned_id = self.network_assigned_id

        network_mid = self.network_mid

        payment_facilitator_id = self.payment_facilitator_id

        payment_facilitator_name = self.payment_facilitator_name

        phone = self.phone

        poi: dict[str, Any] | Unset = UNSET
        if not isinstance(self.poi, Unset):
            poi = self.poi.to_dict()

        postal_code = self.postal_code

        service_geographic_coordinates = self.service_geographic_coordinates

        special_merchant_id = self.special_merchant_id

        state = self.state

        sub_merchant_id = self.sub_merchant_id

        transfer_service_provider_name = self.transfer_service_provider_name

        url = self.url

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
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if country_of_origin is not UNSET:
            field_dict["country_of_origin"] = country_of_origin
        if customer_service_phone is not UNSET:
            field_dict["customer_service_phone"] = customer_service_phone
        if geographic_coordinates is not UNSET:
            field_dict["geographic_coordinates"] = geographic_coordinates
        if independent_sales_organization_id is not UNSET:
            field_dict["independent_sales_organization_id"] = independent_sales_organization_id
        if legal_business_name is not UNSET:
            field_dict["legal_business_name"] = legal_business_name
        if mcc is not UNSET:
            field_dict["mcc"] = mcc
        if mcc_groups is not UNSET:
            field_dict["mcc_groups"] = mcc_groups
        if merchant_tax_id is not UNSET:
            field_dict["merchant_tax_id"] = merchant_tax_id
        if merchant_vat_registration_id is not UNSET:
            field_dict["merchant_vat_registration_id"] = merchant_vat_registration_id
        if mid is not UNSET:
            field_dict["mid"] = mid
        if name is not UNSET:
            field_dict["name"] = name
        if network_assigned_id is not UNSET:
            field_dict["network_assigned_id"] = network_assigned_id
        if network_mid is not UNSET:
            field_dict["network_mid"] = network_mid
        if payment_facilitator_id is not UNSET:
            field_dict["payment_facilitator_id"] = payment_facilitator_id
        if payment_facilitator_name is not UNSET:
            field_dict["payment_facilitator_name"] = payment_facilitator_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if poi is not UNSET:
            field_dict["poi"] = poi
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if service_geographic_coordinates is not UNSET:
            field_dict["service_geographic_coordinates"] = service_geographic_coordinates
        if special_merchant_id is not UNSET:
            field_dict["special_merchant_id"] = special_merchant_id
        if state is not UNSET:
            field_dict["state"] = state
        if sub_merchant_id is not UNSET:
            field_dict["sub_merchant_id"] = sub_merchant_id
        if transfer_service_provider_name is not UNSET:
            field_dict["transfer_service_provider_name"] = transfer_service_provider_name
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.terminal_model import TerminalModel

        d = dict(src_dict)
        address = d.pop("address", UNSET)

        business_registration_id = d.pop("business_registration_id", UNSET)

        _business_registration_id_type = d.pop("business_registration_id_type", UNSET)
        business_registration_id_type: TransactionCardAcceptorBusinessRegistrationIdType | Unset
        if isinstance(_business_registration_id_type, Unset):
            business_registration_id_type = UNSET
        else:
            business_registration_id_type = TransactionCardAcceptorBusinessRegistrationIdType(
                _business_registration_id_type
            )

        city = d.pop("city", UNSET)

        country_code = d.pop("country_code", UNSET)

        country_of_origin = d.pop("country_of_origin", UNSET)

        customer_service_phone = d.pop("customer_service_phone", UNSET)

        geographic_coordinates = d.pop("geographic_coordinates", UNSET)

        independent_sales_organization_id = d.pop("independent_sales_organization_id", UNSET)

        legal_business_name = d.pop("legal_business_name", UNSET)

        mcc = d.pop("mcc", UNSET)

        mcc_groups = cast(list[str], d.pop("mcc_groups", UNSET))

        merchant_tax_id = d.pop("merchant_tax_id", UNSET)

        merchant_vat_registration_id = d.pop("merchant_vat_registration_id", UNSET)

        mid = d.pop("mid", UNSET)

        name = d.pop("name", UNSET)

        network_assigned_id = d.pop("network_assigned_id", UNSET)

        network_mid = d.pop("network_mid", UNSET)

        payment_facilitator_id = d.pop("payment_facilitator_id", UNSET)

        payment_facilitator_name = d.pop("payment_facilitator_name", UNSET)

        phone = d.pop("phone", UNSET)

        _poi = d.pop("poi", UNSET)
        poi: TerminalModel | Unset
        if isinstance(_poi, Unset):
            poi = UNSET
        else:
            poi = TerminalModel.from_dict(_poi)

        postal_code = d.pop("postal_code", UNSET)

        service_geographic_coordinates = d.pop("service_geographic_coordinates", UNSET)

        special_merchant_id = d.pop("special_merchant_id", UNSET)

        state = d.pop("state", UNSET)

        sub_merchant_id = d.pop("sub_merchant_id", UNSET)

        transfer_service_provider_name = d.pop("transfer_service_provider_name", UNSET)

        url = d.pop("url", UNSET)

        transaction_card_acceptor = cls(
            address=address,
            business_registration_id=business_registration_id,
            business_registration_id_type=business_registration_id_type,
            city=city,
            country_code=country_code,
            country_of_origin=country_of_origin,
            customer_service_phone=customer_service_phone,
            geographic_coordinates=geographic_coordinates,
            independent_sales_organization_id=independent_sales_organization_id,
            legal_business_name=legal_business_name,
            mcc=mcc,
            mcc_groups=mcc_groups,
            merchant_tax_id=merchant_tax_id,
            merchant_vat_registration_id=merchant_vat_registration_id,
            mid=mid,
            name=name,
            network_assigned_id=network_assigned_id,
            network_mid=network_mid,
            payment_facilitator_id=payment_facilitator_id,
            payment_facilitator_name=payment_facilitator_name,
            phone=phone,
            poi=poi,
            postal_code=postal_code,
            service_geographic_coordinates=service_geographic_coordinates,
            special_merchant_id=special_merchant_id,
            state=state,
            sub_merchant_id=sub_merchant_id,
            transfer_service_provider_name=transfer_service_provider_name,
            url=url,
        )

        transaction_card_acceptor.additional_properties = d
        return transaction_card_acceptor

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
