from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_product_fulfillment_fulfillment_provider import CardProductFulfillmentFulfillmentProvider
from ..models.card_product_fulfillment_payment_instrument import CardProductFulfillmentPaymentInstrument
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bin_prefix_request import BinPrefixRequest
    from ..models.card_personalization import CardPersonalization
    from ..models.shipping import Shipping


T = TypeVar("T", bound="CardProductFulfillment")


@_attrs_define
class CardProductFulfillment:
    """
    Attributes:
        card_personalization (CardPersonalization): Specifies personalized attributes to be added to the card.
        all_zero_card_security_code (bool | Unset):  Default: False.
        allow_card_creation (bool | Unset):  Default: True.
        bin_issue_country (str | Unset):
        bin_prefix (str | Unset):
        bin_prefixes (list[BinPrefixRequest] | Unset): List of BIN prefixes for multi-BIN support
        bulk_ship (bool | Unset):  Default: False.
        enable_offline_pin (bool | Unset):  Default: False.
        fulfillment_provider (CardProductFulfillmentFulfillmentProvider | Unset):  Default:
            CardProductFulfillmentFulfillmentProvider.PERFECTPLASTIC.
        package_id (str | Unset):  Default: '0'.
        pan_length (str | Unset):  Default: '16'.
        payment_instrument (CardProductFulfillmentPaymentInstrument | Unset):  Default:
            CardProductFulfillmentPaymentInstrument.PHYSICAL_MSR.
        shipping (Shipping | Unset):
        uppercase_name_lines (bool | Unset):  Default: True.
    """

    card_personalization: CardPersonalization
    all_zero_card_security_code: bool | Unset = False
    allow_card_creation: bool | Unset = True
    bin_issue_country: str | Unset = UNSET
    bin_prefix: str | Unset = UNSET
    bin_prefixes: list[BinPrefixRequest] | Unset = UNSET
    bulk_ship: bool | Unset = False
    enable_offline_pin: bool | Unset = False
    fulfillment_provider: CardProductFulfillmentFulfillmentProvider | Unset = (
        CardProductFulfillmentFulfillmentProvider.PERFECTPLASTIC
    )
    package_id: str | Unset = "0"
    pan_length: str | Unset = "16"
    payment_instrument: CardProductFulfillmentPaymentInstrument | Unset = (
        CardProductFulfillmentPaymentInstrument.PHYSICAL_MSR
    )
    shipping: Shipping | Unset = UNSET
    uppercase_name_lines: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_personalization = self.card_personalization.to_dict()

        all_zero_card_security_code = self.all_zero_card_security_code

        allow_card_creation = self.allow_card_creation

        bin_issue_country = self.bin_issue_country

        bin_prefix = self.bin_prefix

        bin_prefixes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bin_prefixes, Unset):
            bin_prefixes = []
            for bin_prefixes_item_data in self.bin_prefixes:
                bin_prefixes_item = bin_prefixes_item_data.to_dict()
                bin_prefixes.append(bin_prefixes_item)

        bulk_ship = self.bulk_ship

        enable_offline_pin = self.enable_offline_pin

        fulfillment_provider: str | Unset = UNSET
        if not isinstance(self.fulfillment_provider, Unset):
            fulfillment_provider = self.fulfillment_provider.value

        package_id = self.package_id

        pan_length = self.pan_length

        payment_instrument: str | Unset = UNSET
        if not isinstance(self.payment_instrument, Unset):
            payment_instrument = self.payment_instrument.value

        shipping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipping, Unset):
            shipping = self.shipping.to_dict()

        uppercase_name_lines = self.uppercase_name_lines

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_personalization": card_personalization,
            }
        )
        if all_zero_card_security_code is not UNSET:
            field_dict["all_zero_card_security_code"] = all_zero_card_security_code
        if allow_card_creation is not UNSET:
            field_dict["allow_card_creation"] = allow_card_creation
        if bin_issue_country is not UNSET:
            field_dict["bin_issue_country"] = bin_issue_country
        if bin_prefix is not UNSET:
            field_dict["bin_prefix"] = bin_prefix
        if bin_prefixes is not UNSET:
            field_dict["bin_prefixes"] = bin_prefixes
        if bulk_ship is not UNSET:
            field_dict["bulk_ship"] = bulk_ship
        if enable_offline_pin is not UNSET:
            field_dict["enable_offline_pin"] = enable_offline_pin
        if fulfillment_provider is not UNSET:
            field_dict["fulfillment_provider"] = fulfillment_provider
        if package_id is not UNSET:
            field_dict["package_id"] = package_id
        if pan_length is not UNSET:
            field_dict["pan_length"] = pan_length
        if payment_instrument is not UNSET:
            field_dict["payment_instrument"] = payment_instrument
        if shipping is not UNSET:
            field_dict["shipping"] = shipping
        if uppercase_name_lines is not UNSET:
            field_dict["uppercase_name_lines"] = uppercase_name_lines

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bin_prefix_request import BinPrefixRequest
        from ..models.card_personalization import CardPersonalization
        from ..models.shipping import Shipping

        d = dict(src_dict)
        card_personalization = CardPersonalization.from_dict(d.pop("card_personalization"))

        all_zero_card_security_code = d.pop("all_zero_card_security_code", UNSET)

        allow_card_creation = d.pop("allow_card_creation", UNSET)

        bin_issue_country = d.pop("bin_issue_country", UNSET)

        bin_prefix = d.pop("bin_prefix", UNSET)

        _bin_prefixes = d.pop("bin_prefixes", UNSET)
        bin_prefixes: list[BinPrefixRequest] | Unset = UNSET
        if _bin_prefixes is not UNSET:
            bin_prefixes = []
            for bin_prefixes_item_data in _bin_prefixes:
                bin_prefixes_item = BinPrefixRequest.from_dict(bin_prefixes_item_data)

                bin_prefixes.append(bin_prefixes_item)

        bulk_ship = d.pop("bulk_ship", UNSET)

        enable_offline_pin = d.pop("enable_offline_pin", UNSET)

        _fulfillment_provider = d.pop("fulfillment_provider", UNSET)
        fulfillment_provider: CardProductFulfillmentFulfillmentProvider | Unset
        if isinstance(_fulfillment_provider, Unset):
            fulfillment_provider = UNSET
        else:
            fulfillment_provider = CardProductFulfillmentFulfillmentProvider(_fulfillment_provider)

        package_id = d.pop("package_id", UNSET)

        pan_length = d.pop("pan_length", UNSET)

        _payment_instrument = d.pop("payment_instrument", UNSET)
        payment_instrument: CardProductFulfillmentPaymentInstrument | Unset
        if isinstance(_payment_instrument, Unset):
            payment_instrument = UNSET
        else:
            payment_instrument = CardProductFulfillmentPaymentInstrument(_payment_instrument)

        _shipping = d.pop("shipping", UNSET)
        shipping: Shipping | Unset
        if isinstance(_shipping, Unset):
            shipping = UNSET
        else:
            shipping = Shipping.from_dict(_shipping)

        uppercase_name_lines = d.pop("uppercase_name_lines", UNSET)

        card_product_fulfillment = cls(
            card_personalization=card_personalization,
            all_zero_card_security_code=all_zero_card_security_code,
            allow_card_creation=allow_card_creation,
            bin_issue_country=bin_issue_country,
            bin_prefix=bin_prefix,
            bin_prefixes=bin_prefixes,
            bulk_ship=bulk_ship,
            enable_offline_pin=enable_offline_pin,
            fulfillment_provider=fulfillment_provider,
            package_id=package_id,
            pan_length=pan_length,
            payment_instrument=payment_instrument,
            shipping=shipping,
            uppercase_name_lines=uppercase_name_lines,
        )

        card_product_fulfillment.additional_properties = d
        return card_product_fulfillment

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
