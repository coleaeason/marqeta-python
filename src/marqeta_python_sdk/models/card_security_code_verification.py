from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_security_code_verification_type import CardSecurityCodeVerificationType

if TYPE_CHECKING:
    from ..models.response import Response


T = TypeVar("T", bound="CardSecurityCodeVerification")


@_attrs_define
class CardSecurityCodeVerification:
    """Contains information about a verification check performed on the card's security code.

    Attributes:
        response (Response): Response codes and memos for account name verification, address verification, card security
            verification, and transactions.
        type_ (CardSecurityCodeVerificationType): Indicates the type of security code.
            Can have these possible values:

            * *CVV1* – the security code stored in the magnetic stripe on the card.
            * *CVV2* – the security code printed on the card.
            * *ICVV* – the security code stored on the chip of the card.
            * *DCVV* – a dynamic security code used in some contactless payments when a card or device is tapped against the
            card reader.
    """

    response: Response
    type_: CardSecurityCodeVerificationType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        response = self.response.to_dict()

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "response": response,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.response import Response

        d = dict(src_dict)
        response = Response.from_dict(d.pop("response"))

        type_ = CardSecurityCodeVerificationType(d.pop("type"))

        card_security_code_verification = cls(
            response=response,
            type_=type_,
        )

        card_security_code_verification.additional_properties = d
        return card_security_code_verification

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
