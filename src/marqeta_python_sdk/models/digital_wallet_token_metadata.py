from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DigitalWalletTokenMetadata")


@_attrs_define
class DigitalWalletTokenMetadata:
    """Contains additional information about the digital wallet token.

    Attributes:
        cardproduct_preferred_notification_language (str | Unset): Language specified in the
            `config.transaction_controls.notification_language` field of the card product:

            * *ces* – Czech
            * *deu* – German
            * *eng* – English
            * *fra* – French
            * *grc* – Greek
            * *ita* – Italian
            * *nld* – Dutch
            * *pol* – Polish
            * *por* – Portuguese
            * *rou* – Romanian
            * *spa* – Spanish
            * *swe* – Swedish

            By default, notifications are sent in English.

            The ISO maintains the link:https://www.iso.org/iso-3166-country-codes.html[full list of ISO 3166 two- and three-
            digit numeric country codes, window="_blank"].
        issuer_product_config_id (str | Unset): Unique identifier of the product configuration on the Marqeta platform.
    """

    cardproduct_preferred_notification_language: str | Unset = UNSET
    issuer_product_config_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cardproduct_preferred_notification_language = self.cardproduct_preferred_notification_language

        issuer_product_config_id = self.issuer_product_config_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cardproduct_preferred_notification_language is not UNSET:
            field_dict["cardproduct_preferred_notification_language"] = cardproduct_preferred_notification_language
        if issuer_product_config_id is not UNSET:
            field_dict["issuer_product_config_id"] = issuer_product_config_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cardproduct_preferred_notification_language = d.pop("cardproduct_preferred_notification_language", UNSET)

        issuer_product_config_id = d.pop("issuer_product_config_id", UNSET)

        digital_wallet_token_metadata = cls(
            cardproduct_preferred_notification_language=cardproduct_preferred_notification_language,
            issuer_product_config_id=issuer_product_config_id,
        )

        digital_wallet_token_metadata.additional_properties = d
        return digital_wallet_token_metadata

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
