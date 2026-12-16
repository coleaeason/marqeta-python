from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cardholder_verification_result import CardholderVerificationResult
from ..models.cardholder_verification_verification_method import CardholderVerificationVerificationMethod
from ..types import UNSET, Unset

T = TypeVar("T", bound="CardholderVerification")


@_attrs_define
class CardholderVerification:
    """
    Attributes:
        result (CardholderVerificationResult | Unset): Biometric verification result
        verification_method (CardholderVerificationVerificationMethod | Unset): Cardholder verification method
    """

    result: CardholderVerificationResult | Unset = UNSET
    verification_method: CardholderVerificationVerificationMethod | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.value

        verification_method: str | Unset = UNSET
        if not isinstance(self.verification_method, Unset):
            verification_method = self.verification_method.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if result is not UNSET:
            field_dict["result"] = result
        if verification_method is not UNSET:
            field_dict["verification_method"] = verification_method

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: CardholderVerificationResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = CardholderVerificationResult(_result)

        _verification_method = d.pop("verification_method", UNSET)
        verification_method: CardholderVerificationVerificationMethod | Unset
        if isinstance(_verification_method, Unset):
            verification_method = UNSET
        else:
            verification_method = CardholderVerificationVerificationMethod(_verification_method)

        cardholder_verification = cls(
            result=result,
            verification_method=verification_method,
        )

        cardholder_verification.additional_properties = d
        return cardholder_verification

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
