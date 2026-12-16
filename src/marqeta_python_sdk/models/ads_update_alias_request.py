from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_consent import AdsConsent
    from ..models.ads_identification import AdsIdentification
    from ..models.ads_profile import AdsProfile


T = TypeVar("T", bound="AdsUpdateAliasRequest")


@_attrs_define
class AdsUpdateAliasRequest:
    """Ads update alias request.

    Attributes:
        consent (AdsConsent): Visa Alias Directory Service (ADS) consent information.
        profile (AdsProfile): Alias Directory Service (ADS) profile information.
        identification (AdsIdentification | Unset): Identification of the user associated with the Visa Alias.
    """

    consent: AdsConsent
    profile: AdsProfile
    identification: AdsIdentification | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        consent = self.consent.to_dict()

        profile = self.profile.to_dict()

        identification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.identification, Unset):
            identification = self.identification.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "consent": consent,
                "profile": profile,
            }
        )
        if identification is not UNSET:
            field_dict["identification"] = identification

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_consent import AdsConsent
        from ..models.ads_identification import AdsIdentification
        from ..models.ads_profile import AdsProfile

        d = dict(src_dict)
        consent = AdsConsent.from_dict(d.pop("consent"))

        profile = AdsProfile.from_dict(d.pop("profile"))

        _identification = d.pop("identification", UNSET)
        identification: AdsIdentification | Unset
        if isinstance(_identification, Unset):
            identification = UNSET
        else:
            identification = AdsIdentification.from_dict(_identification)

        ads_update_alias_request = cls(
            consent=consent,
            profile=profile,
            identification=identification,
        )

        ads_update_alias_request.additional_properties = d
        return ads_update_alias_request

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
