from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_identification_type import AdsIdentificationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_verification_details import AdsVerificationDetails


T = TypeVar("T", bound="AdsIdentification")


@_attrs_define
class AdsIdentification:
    """Identification of the user associated with the Visa Alias.

    Attributes:
        type_ (AdsIdentificationType): Type of identification provided by the user associated with the Visa Alias.
        value (str): Value of the identification provided by the user associated with the Visa Alias, which is used to
            validate the user.
            Passport number, for example.
        verification_details (AdsVerificationDetails | Unset): Verification details associated with the Visa Alias.

            This field is returned if it exists in the resource.
    """

    type_: AdsIdentificationType
    value: str
    verification_details: AdsVerificationDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        value = self.value

        verification_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.verification_details, Unset):
            verification_details = self.verification_details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "value": value,
            }
        )
        if verification_details is not UNSET:
            field_dict["verificationDetails"] = verification_details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_verification_details import AdsVerificationDetails

        d = dict(src_dict)
        type_ = AdsIdentificationType(d.pop("type"))

        value = d.pop("value")

        _verification_details = d.pop("verificationDetails", UNSET)
        verification_details: AdsVerificationDetails | Unset
        if isinstance(_verification_details, Unset):
            verification_details = UNSET
        else:
            verification_details = AdsVerificationDetails.from_dict(_verification_details)

        ads_identification = cls(
            type_=type_,
            value=value,
            verification_details=verification_details,
        )

        ads_identification.additional_properties = d
        return ads_identification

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
