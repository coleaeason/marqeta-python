from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActivationActions")


@_attrs_define
class ActivationActions:
    """Defines actions to execute when the card is activated.
    The fields in this object are mutually exclusive.

        Attributes:
            swap_digital_wallet_tokens_from_card_token (str | Unset): Moves all digital wallet tokens from the specified
                card to the new card.

                Not relevant when `reissue_pan_from_card_token` is set.

                Send a `GET` request to `/cards/user/{token}` to retrieve card tokens for a particular user.
            terminate_reissued_source_card (bool | Unset): If you are reissuing a card, the source card is terminated by
                default.
                To prevent the source card from being terminated, set this field to `false`.

                Only relevant when `reissue_pan_from_card_token` is set. Default: True.
    """

    swap_digital_wallet_tokens_from_card_token: str | Unset = UNSET
    terminate_reissued_source_card: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        swap_digital_wallet_tokens_from_card_token = self.swap_digital_wallet_tokens_from_card_token

        terminate_reissued_source_card = self.terminate_reissued_source_card

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if swap_digital_wallet_tokens_from_card_token is not UNSET:
            field_dict["swap_digital_wallet_tokens_from_card_token"] = swap_digital_wallet_tokens_from_card_token
        if terminate_reissued_source_card is not UNSET:
            field_dict["terminate_reissued_source_card"] = terminate_reissued_source_card

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        swap_digital_wallet_tokens_from_card_token = d.pop("swap_digital_wallet_tokens_from_card_token", UNSET)

        terminate_reissued_source_card = d.pop("terminate_reissued_source_card", UNSET)

        activation_actions = cls(
            swap_digital_wallet_tokens_from_card_token=swap_digital_wallet_tokens_from_card_token,
            terminate_reissued_source_card=terminate_reissued_source_card,
        )

        activation_actions.additional_properties = d
        return activation_actions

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
