from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdsVerificationDetails")


@_attrs_define
class AdsVerificationDetails:
    """Verification details associated with the Visa Alias.

    This field is returned if it exists in the resource.

        Attributes:
            auth_date_time (datetime.datetime | Unset): Time when the user provided the credentials for verification in ISO
                UTC format.
            auth_method_reference (str | Unset): Authentication method used when the user provided the credentials for
                verification.
            creation_date_time (datetime.datetime | Unset): Time when the user was created or enrolled in ISO UTC format.
            verified_email (bool | Unset): Returns `true` if an email was verified during the verification process.
                This email does not need to match the Alias or contact info if an email was used.
            verified_phone (bool | Unset): Returns `true` if a phone number was verified during the verification process.
                This phone number does not need to match the Alias or contact info if a phone number was used.
    """

    auth_date_time: datetime.datetime | Unset = UNSET
    auth_method_reference: str | Unset = UNSET
    creation_date_time: datetime.datetime | Unset = UNSET
    verified_email: bool | Unset = UNSET
    verified_phone: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auth_date_time: str | Unset = UNSET
        if not isinstance(self.auth_date_time, Unset):
            auth_date_time = self.auth_date_time.isoformat()

        auth_method_reference = self.auth_method_reference

        creation_date_time: str | Unset = UNSET
        if not isinstance(self.creation_date_time, Unset):
            creation_date_time = self.creation_date_time.isoformat()

        verified_email = self.verified_email

        verified_phone = self.verified_phone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auth_date_time is not UNSET:
            field_dict["authDateTime"] = auth_date_time
        if auth_method_reference is not UNSET:
            field_dict["authMethodReference"] = auth_method_reference
        if creation_date_time is not UNSET:
            field_dict["creationDateTime"] = creation_date_time
        if verified_email is not UNSET:
            field_dict["verifiedEmail"] = verified_email
        if verified_phone is not UNSET:
            field_dict["verifiedPhone"] = verified_phone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _auth_date_time = d.pop("authDateTime", UNSET)
        auth_date_time: datetime.datetime | Unset
        if isinstance(_auth_date_time, Unset):
            auth_date_time = UNSET
        else:
            auth_date_time = datetime.datetime.fromisoformat(_auth_date_time)

        auth_method_reference = d.pop("authMethodReference", UNSET)

        _creation_date_time = d.pop("creationDateTime", UNSET)
        creation_date_time: datetime.datetime | Unset
        if isinstance(_creation_date_time, Unset):
            creation_date_time = UNSET
        else:
            creation_date_time = datetime.datetime.fromisoformat(_creation_date_time)

        verified_email = d.pop("verifiedEmail", UNSET)

        verified_phone = d.pop("verifiedPhone", UNSET)

        ads_verification_details = cls(
            auth_date_time=auth_date_time,
            auth_method_reference=auth_method_reference,
            creation_date_time=creation_date_time,
            verified_email=verified_email,
            verified_phone=verified_phone,
        )

        ads_verification_details.additional_properties = d
        return ads_verification_details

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
