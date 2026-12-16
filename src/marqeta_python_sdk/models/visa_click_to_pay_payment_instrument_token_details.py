from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VisaClickToPayPaymentInstrumentTokenDetails")


@_attrs_define
class VisaClickToPayPaymentInstrumentTokenDetails:
    """
    Attributes:
        token_reference_id (str): Unique reference identifier for the token.
        token_requestor_id (str): Unique token requestor identifier.
    """

    token_reference_id: str
    token_requestor_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_reference_id = self.token_reference_id

        token_requestor_id = self.token_requestor_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tokenReferenceID": token_reference_id,
                "tokenRequestorID": token_requestor_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token_reference_id = d.pop("tokenReferenceID")

        token_requestor_id = d.pop("tokenRequestorID")

        visa_click_to_pay_payment_instrument_token_details = cls(
            token_reference_id=token_reference_id,
            token_requestor_id=token_requestor_id,
        )

        visa_click_to_pay_payment_instrument_token_details.additional_properties = d
        return visa_click_to_pay_payment_instrument_token_details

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
