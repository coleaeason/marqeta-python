from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_alias_response_yaml_alias_type import AdsAliasResponseYamlAliasType
from ..models.ads_alias_response_yaml_status import AdsAliasResponseYamlStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_consent import AdsConsent
    from ..models.ads_identification import AdsIdentification
    from ..models.ads_profile import AdsProfile


T = TypeVar("T", bound="AdsAliasResponseYaml")


@_attrs_define
class AdsAliasResponseYaml:
    """Visa Alias response object for retrieving information.

    Attributes:
        alias_type (AdsAliasResponseYamlAliasType | Unset): Type of Visa Alias in the Alias Directory Service (ADS)
            profile.
            Visa supports phone and email as Visa Alias types that can be used in place of sensitive payment credentials.

            This field is returned if it exists in the resource.
        alias_value (str | Unset): Visa Alias value, which can be an email, a phone number, ID of an alias directory, or
            a payname.

            If a phone number is used for the Visa Alias, it must follow ITU-T E.164 (2010) number structure.
            *NOTE:* In the E.164 format, the "+" sign is not included.
        consent (AdsConsent | Unset): Visa Alias Directory Service (ADS) consent information.
        created_on (datetime.datetime | Unset): Date and time when the Visa Alias was created.
        identification (AdsIdentification | Unset): Identification of the user associated with the Visa Alias.
        last_modified_on (datetime.datetime | Unset): Date and time when the Visa Alias was last modified.
        profile (AdsProfile | Unset): Alias Directory Service (ADS) profile information.
        status (AdsAliasResponseYamlStatus | Unset): Status of the Visa Alias.
    """

    alias_type: AdsAliasResponseYamlAliasType | Unset = UNSET
    alias_value: str | Unset = UNSET
    consent: AdsConsent | Unset = UNSET
    created_on: datetime.datetime | Unset = UNSET
    identification: AdsIdentification | Unset = UNSET
    last_modified_on: datetime.datetime | Unset = UNSET
    profile: AdsProfile | Unset = UNSET
    status: AdsAliasResponseYamlStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias_type: str | Unset = UNSET
        if not isinstance(self.alias_type, Unset):
            alias_type = self.alias_type.value

        alias_value = self.alias_value

        consent: dict[str, Any] | Unset = UNSET
        if not isinstance(self.consent, Unset):
            consent = self.consent.to_dict()

        created_on: str | Unset = UNSET
        if not isinstance(self.created_on, Unset):
            created_on = self.created_on.isoformat()

        identification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.identification, Unset):
            identification = self.identification.to_dict()

        last_modified_on: str | Unset = UNSET
        if not isinstance(self.last_modified_on, Unset):
            last_modified_on = self.last_modified_on.isoformat()

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias_type is not UNSET:
            field_dict["aliasType"] = alias_type
        if alias_value is not UNSET:
            field_dict["aliasValue"] = alias_value
        if consent is not UNSET:
            field_dict["consent"] = consent
        if created_on is not UNSET:
            field_dict["createdOn"] = created_on
        if identification is not UNSET:
            field_dict["identification"] = identification
        if last_modified_on is not UNSET:
            field_dict["lastModifiedOn"] = last_modified_on
        if profile is not UNSET:
            field_dict["profile"] = profile
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_consent import AdsConsent
        from ..models.ads_identification import AdsIdentification
        from ..models.ads_profile import AdsProfile

        d = dict(src_dict)
        _alias_type = d.pop("aliasType", UNSET)
        alias_type: AdsAliasResponseYamlAliasType | Unset
        if isinstance(_alias_type, Unset):
            alias_type = UNSET
        else:
            alias_type = AdsAliasResponseYamlAliasType(_alias_type)

        alias_value = d.pop("aliasValue", UNSET)

        _consent = d.pop("consent", UNSET)
        consent: AdsConsent | Unset
        if isinstance(_consent, Unset):
            consent = UNSET
        else:
            consent = AdsConsent.from_dict(_consent)

        _created_on = d.pop("createdOn", UNSET)
        created_on: datetime.datetime | Unset
        if isinstance(_created_on, Unset):
            created_on = UNSET
        else:
            created_on = datetime.datetime.fromisoformat(_created_on)

        _identification = d.pop("identification", UNSET)
        identification: AdsIdentification | Unset
        if isinstance(_identification, Unset):
            identification = UNSET
        else:
            identification = AdsIdentification.from_dict(_identification)

        _last_modified_on = d.pop("lastModifiedOn", UNSET)
        last_modified_on: datetime.datetime | Unset
        if isinstance(_last_modified_on, Unset):
            last_modified_on = UNSET
        else:
            last_modified_on = datetime.datetime.fromisoformat(_last_modified_on)

        _profile = d.pop("profile", UNSET)
        profile: AdsProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = AdsProfile.from_dict(_profile)

        _status = d.pop("status", UNSET)
        status: AdsAliasResponseYamlStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AdsAliasResponseYamlStatus(_status)

        ads_alias_response_yaml = cls(
            alias_type=alias_type,
            alias_value=alias_value,
            consent=consent,
            created_on=created_on,
            identification=identification,
            last_modified_on=last_modified_on,
            profile=profile,
            status=status,
        )

        ads_alias_response_yaml.additional_properties = d
        return ads_alias_response_yaml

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
