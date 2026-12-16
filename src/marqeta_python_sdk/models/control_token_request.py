from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.control_token_request_controltoken_type import ControlTokenRequestControltokenType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ControlTokenRequest")


@_attrs_define
class ControlTokenRequest:
    """
    Attributes:
        card_token (str): The unique identifier of the card for which you want to generate a control token.
        controltoken_type (ControlTokenRequestControltokenType | Unset): Specifies the type of action completed by this
            request.

            *WARNING:* Sending a request to this endpoint with a `REVEAL_PIN` control token requires PCI DSS compliance.

            The lifespan of the control token depends on the token type:

            * *SET_PIN:* 60 minutes
            * *REVEAL_PIN:* 5 minutes
    """

    card_token: str
    controltoken_type: ControlTokenRequestControltokenType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        controltoken_type: str | Unset = UNSET
        if not isinstance(self.controltoken_type, Unset):
            controltoken_type = self.controltoken_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
            }
        )
        if controltoken_type is not UNSET:
            field_dict["controltoken_type"] = controltoken_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_token = d.pop("card_token")

        _controltoken_type = d.pop("controltoken_type", UNSET)
        controltoken_type: ControlTokenRequestControltokenType | Unset
        if isinstance(_controltoken_type, Unset):
            controltoken_type = UNSET
        else:
            controltoken_type = ControlTokenRequestControltokenType(_controltoken_type)

        control_token_request = cls(
            card_token=card_token,
            controltoken_type=controltoken_type,
        )

        control_token_request.additional_properties = d
        return control_token_request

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
