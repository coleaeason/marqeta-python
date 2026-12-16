from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provisioning_controls import ProvisioningControls


T = TypeVar("T", bound="DigitalWalletTokenization")


@_attrs_define
class DigitalWalletTokenization:
    """
    Attributes:
        card_art_id (str | Unset):
        provisioning_controls (ProvisioningControls | Unset):
    """

    card_art_id: str | Unset = UNSET
    provisioning_controls: ProvisioningControls | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_art_id = self.card_art_id

        provisioning_controls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provisioning_controls, Unset):
            provisioning_controls = self.provisioning_controls.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card_art_id is not UNSET:
            field_dict["card_art_id"] = card_art_id
        if provisioning_controls is not UNSET:
            field_dict["provisioning_controls"] = provisioning_controls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provisioning_controls import ProvisioningControls

        d = dict(src_dict)
        card_art_id = d.pop("card_art_id", UNSET)

        _provisioning_controls = d.pop("provisioning_controls", UNSET)
        provisioning_controls: ProvisioningControls | Unset
        if isinstance(_provisioning_controls, Unset):
            provisioning_controls = UNSET
        else:
            provisioning_controls = ProvisioningControls.from_dict(_provisioning_controls)

        digital_wallet_tokenization = cls(
            card_art_id=card_art_id,
            provisioning_controls=provisioning_controls,
        )

        digital_wallet_tokenization.additional_properties = d
        return digital_wallet_tokenization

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
