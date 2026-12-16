from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_contact_info import AdsContactInfo


T = TypeVar("T", bound="AdsProfile")


@_attrs_define
class AdsProfile:
    """Alias Directory Service (ADS) profile information.

    Attributes:
        first_name (str): First name in the Alias Directory Service (ADS) profile.
        last_name (str): Last name in the Alias Directory Service (ADS) profile.
            Participants in the CEMEA and EU regions must only use the initial of the consumer’s last name followed by a
            period to create or modify a Visa Alias record.
        contact_info (list[AdsContactInfo] | Unset): Contact information in the Alias Directory Service (ADS) profile.

            This array is returned if the Visa Alias' contact information details exist.
        date_of_birth (datetime.date | Unset): Date of birth in the Alias Directory Service (ADS) profile.

            This field is returned if it exists in the resource.
        first_name_local (str | Unset): First name in the Alias Directory Service (ADS) profile, expressed in the user's
            local language.

            This field is returned if it exists in the resource.
        last_name_local (str | Unset): Last name in the Alias Directory Service (ADS) profile, expressed in the user's
            local language.

            This field is returned if it exists in the resource.
        middle_name (str | Unset): Middle name in the Alias Directory Service (ADS) profile.

            This field is returned if it exists in the resource.
        middle_name_local (str | Unset): Middle name in the Alias Directory Service (ADS) profile, expressed in the
            user's local language.

            This field is returned if it exists in the resource.
        preferred_name (str | Unset): Preferred name in the Alias Directory Service (ADS) profile, as provided by the
            user.

            This field is returned if it exists in the resource.
    """

    first_name: str
    last_name: str
    contact_info: list[AdsContactInfo] | Unset = UNSET
    date_of_birth: datetime.date | Unset = UNSET
    first_name_local: str | Unset = UNSET
    last_name_local: str | Unset = UNSET
    middle_name: str | Unset = UNSET
    middle_name_local: str | Unset = UNSET
    preferred_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        contact_info: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.contact_info, Unset):
            contact_info = []
            for contact_info_item_data in self.contact_info:
                contact_info_item = contact_info_item_data.to_dict()
                contact_info.append(contact_info_item)

        date_of_birth: str | Unset = UNSET
        if not isinstance(self.date_of_birth, Unset):
            date_of_birth = self.date_of_birth.isoformat()

        first_name_local = self.first_name_local

        last_name_local = self.last_name_local

        middle_name = self.middle_name

        middle_name_local = self.middle_name_local

        preferred_name = self.preferred_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "firstName": first_name,
                "lastName": last_name,
            }
        )
        if contact_info is not UNSET:
            field_dict["contactInfo"] = contact_info
        if date_of_birth is not UNSET:
            field_dict["dateOfBirth"] = date_of_birth
        if first_name_local is not UNSET:
            field_dict["firstNameLocal"] = first_name_local
        if last_name_local is not UNSET:
            field_dict["lastNameLocal"] = last_name_local
        if middle_name is not UNSET:
            field_dict["middleName"] = middle_name
        if middle_name_local is not UNSET:
            field_dict["middleNameLocal"] = middle_name_local
        if preferred_name is not UNSET:
            field_dict["preferredName"] = preferred_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_contact_info import AdsContactInfo

        d = dict(src_dict)
        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        _contact_info = d.pop("contactInfo", UNSET)
        contact_info: list[AdsContactInfo] | Unset = UNSET
        if _contact_info is not UNSET:
            contact_info = []
            for contact_info_item_data in _contact_info:
                contact_info_item = AdsContactInfo.from_dict(contact_info_item_data)

                contact_info.append(contact_info_item)

        _date_of_birth = d.pop("dateOfBirth", UNSET)
        date_of_birth: datetime.date | Unset
        if isinstance(_date_of_birth, Unset):
            date_of_birth = UNSET
        else:
            date_of_birth = datetime.date.fromisoformat(_date_of_birth)

        first_name_local = d.pop("firstNameLocal", UNSET)

        last_name_local = d.pop("lastNameLocal", UNSET)

        middle_name = d.pop("middleName", UNSET)

        middle_name_local = d.pop("middleNameLocal", UNSET)

        preferred_name = d.pop("preferredName", UNSET)

        ads_profile = cls(
            first_name=first_name,
            last_name=last_name,
            contact_info=contact_info,
            date_of_birth=date_of_birth,
            first_name_local=first_name_local,
            last_name_local=last_name_local,
            middle_name=middle_name,
            middle_name_local=middle_name_local,
            preferred_name=preferred_name,
        )

        ads_profile.additional_properties = d
        return ads_profile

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
