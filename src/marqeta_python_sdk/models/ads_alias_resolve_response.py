from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_card_response import AdsCardResponse
    from ..models.ads_identification import AdsIdentification
    from ..models.ads_profile import AdsProfile


T = TypeVar("T", bound="AdsAliasResolveResponse")


@_attrs_define
class AdsAliasResolveResponse:
    """Response object to resolve one or more Visa Aliases.

    Attributes:
        profile (AdsProfile): Alias Directory Service (ADS) profile information.
        directory_name (str | Unset): The directory name of the Visa Alias.
        identification (AdsIdentification | Unset): Identification of the user associated with the Visa Alias.
        payment_credentials (list[AdsCardResponse] | Unset): List of payment credentials associated with the Visa Alias.
    """

    profile: AdsProfile
    directory_name: str | Unset = UNSET
    identification: AdsIdentification | Unset = UNSET
    payment_credentials: list[AdsCardResponse] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profile = self.profile.to_dict()

        directory_name = self.directory_name

        identification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.identification, Unset):
            identification = self.identification.to_dict()

        payment_credentials: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.payment_credentials, Unset):
            payment_credentials = []
            for payment_credentials_item_data in self.payment_credentials:
                payment_credentials_item = payment_credentials_item_data.to_dict()
                payment_credentials.append(payment_credentials_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "profile": profile,
            }
        )
        if directory_name is not UNSET:
            field_dict["directoryName"] = directory_name
        if identification is not UNSET:
            field_dict["identification"] = identification
        if payment_credentials is not UNSET:
            field_dict["paymentCredentials"] = payment_credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_card_response import AdsCardResponse
        from ..models.ads_identification import AdsIdentification
        from ..models.ads_profile import AdsProfile

        d = dict(src_dict)
        profile = AdsProfile.from_dict(d.pop("profile"))

        directory_name = d.pop("directoryName", UNSET)

        _identification = d.pop("identification", UNSET)
        identification: AdsIdentification | Unset
        if isinstance(_identification, Unset):
            identification = UNSET
        else:
            identification = AdsIdentification.from_dict(_identification)

        _payment_credentials = d.pop("paymentCredentials", UNSET)
        payment_credentials: list[AdsCardResponse] | Unset = UNSET
        if _payment_credentials is not UNSET:
            payment_credentials = []
            for payment_credentials_item_data in _payment_credentials:
                payment_credentials_item = AdsCardResponse.from_dict(payment_credentials_item_data)

                payment_credentials.append(payment_credentials_item)

        ads_alias_resolve_response = cls(
            profile=profile,
            directory_name=directory_name,
            identification=identification,
            payment_credentials=payment_credentials,
        )

        ads_alias_resolve_response.additional_properties = d
        return ads_alias_resolve_response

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
