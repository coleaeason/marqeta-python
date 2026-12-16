from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.digital_wallet_token_address_verification import DigitalWalletTokenAddressVerification


T = TypeVar("T", bound="WalletProviderCardOnFile")


@_attrs_define
class WalletProviderCardOnFile:
    """
    Attributes:
        address_verification (DigitalWalletTokenAddressVerification | Unset):
        enabled (bool | Unset): Specifies if the card on file is enabled. Default: False.
    """

    address_verification: DigitalWalletTokenAddressVerification | Unset = UNSET
    enabled: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address_verification, Unset):
            address_verification = self.address_verification.to_dict()

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address_verification is not UNSET:
            field_dict["address_verification"] = address_verification
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.digital_wallet_token_address_verification import DigitalWalletTokenAddressVerification

        d = dict(src_dict)
        _address_verification = d.pop("address_verification", UNSET)
        address_verification: DigitalWalletTokenAddressVerification | Unset
        if isinstance(_address_verification, Unset):
            address_verification = UNSET
        else:
            address_verification = DigitalWalletTokenAddressVerification.from_dict(_address_verification)

        enabled = d.pop("enabled", UNSET)

        wallet_provider_card_on_file = cls(
            address_verification=address_verification,
            enabled=enabled,
        )

        wallet_provider_card_on_file.additional_properties = d
        return wallet_provider_card_on_file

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
