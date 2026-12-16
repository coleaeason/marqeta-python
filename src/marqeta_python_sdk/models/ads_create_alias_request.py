from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_create_alias_request_alias_type import AdsCreateAliasRequestAliasType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_card_details_request import AdsCardDetailsRequest
    from ..models.ads_consent import AdsConsent
    from ..models.ads_identification import AdsIdentification
    from ..models.ads_profile import AdsProfile


T = TypeVar("T", bound="AdsCreateAliasRequest")


@_attrs_define
class AdsCreateAliasRequest:
    """
    Attributes:
        alias_type (AdsCreateAliasRequestAliasType): Type of Visa Alias in the Alias Directory Service (ADS) profile.
            Visa supports phone and email as Visa Alias types that can be used in place of sensitive payment credentials
            details.
        alias_value (str): Visa Alias value, which can be an email, a phone number, ID of an alias directory, or a
            payname.

            If a phone number is used for the Visa Alias, it must follow ITU-T E.164 (2010) number structure.
            *NOTE:* In the E.164 format, the "+" sign is not included.
        consent (AdsConsent): Visa Alias Directory Service (ADS) consent information.
        payment_credentials (list[AdsCardDetailsRequest]): List of payment credentials associated with the Visa Alias.

            This array is returned if the Visa Alias exists and one or more payment credentials are linked to it.
        profile (AdsProfile): Alias Directory Service (ADS) profile information.
        user_token (str): Unique identifier of the user.
        identification (AdsIdentification | Unset): Identification of the user associated with the Visa Alias.
    """

    alias_type: AdsCreateAliasRequestAliasType
    alias_value: str
    consent: AdsConsent
    payment_credentials: list[AdsCardDetailsRequest]
    profile: AdsProfile
    user_token: str
    identification: AdsIdentification | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias_type = self.alias_type.value

        alias_value = self.alias_value

        consent = self.consent.to_dict()

        payment_credentials = []
        for payment_credentials_item_data in self.payment_credentials:
            payment_credentials_item = payment_credentials_item_data.to_dict()
            payment_credentials.append(payment_credentials_item)

        profile = self.profile.to_dict()

        user_token = self.user_token

        identification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.identification, Unset):
            identification = self.identification.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aliasType": alias_type,
                "aliasValue": alias_value,
                "consent": consent,
                "paymentCredentials": payment_credentials,
                "profile": profile,
                "userToken": user_token,
            }
        )
        if identification is not UNSET:
            field_dict["identification"] = identification

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_card_details_request import AdsCardDetailsRequest
        from ..models.ads_consent import AdsConsent
        from ..models.ads_identification import AdsIdentification
        from ..models.ads_profile import AdsProfile

        d = dict(src_dict)
        alias_type = AdsCreateAliasRequestAliasType(d.pop("aliasType"))

        alias_value = d.pop("aliasValue")

        consent = AdsConsent.from_dict(d.pop("consent"))

        payment_credentials = []
        _payment_credentials = d.pop("paymentCredentials")
        for payment_credentials_item_data in _payment_credentials:
            payment_credentials_item = AdsCardDetailsRequest.from_dict(payment_credentials_item_data)

            payment_credentials.append(payment_credentials_item)

        profile = AdsProfile.from_dict(d.pop("profile"))

        user_token = d.pop("userToken")

        _identification = d.pop("identification", UNSET)
        identification: AdsIdentification | Unset
        if isinstance(_identification, Unset):
            identification = UNSET
        else:
            identification = AdsIdentification.from_dict(_identification)

        ads_create_alias_request = cls(
            alias_type=alias_type,
            alias_value=alias_value,
            consent=consent,
            payment_credentials=payment_credentials,
            profile=profile,
            user_token=user_token,
            identification=identification,
        )

        ads_create_alias_request.additional_properties = d
        return ads_create_alias_request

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
