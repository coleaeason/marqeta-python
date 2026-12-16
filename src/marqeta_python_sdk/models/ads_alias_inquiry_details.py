from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_alias_inquiry_details_alias_type import AdsAliasInquiryDetailsAliasType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_directory_object import AdsDirectoryObject


T = TypeVar("T", bound="AdsAliasInquiryDetails")


@_attrs_define
class AdsAliasInquiryDetails:
    """Visa Alias information associated with existing records.

    Attributes:
        alias_type (AdsAliasInquiryDetailsAliasType | Unset): Type of Visa Alias in the Alias Directory Service (ADS)
            profile.
            Visa supports phone and email as Visa Alias types that can be used in place of sensitive payment credentials
            details.

            This field is returned if it exists in the resource.
        alias_value (str | Unset): Visa Alias value, which can be an email, a phone number, ID of an alias directory, or
            a payname.

            If a phone number is used for the Visa Alias, it must follow ITU-T E.164 (2010) number structure.
            *NOTE:* In the E.164 format, the "+" sign is not included.
        directories (list[AdsDirectoryObject] | Unset): List of directories associated with the Visa Alias.
        directories_names (list[str] | Unset): List of directory names associated with the Visa Alias.
    """

    alias_type: AdsAliasInquiryDetailsAliasType | Unset = UNSET
    alias_value: str | Unset = UNSET
    directories: list[AdsDirectoryObject] | Unset = UNSET
    directories_names: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias_type: str | Unset = UNSET
        if not isinstance(self.alias_type, Unset):
            alias_type = self.alias_type.value

        alias_value = self.alias_value

        directories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.directories, Unset):
            directories = []
            for directories_item_data in self.directories:
                directories_item = directories_item_data.to_dict()
                directories.append(directories_item)

        directories_names: list[str] | Unset = UNSET
        if not isinstance(self.directories_names, Unset):
            directories_names = self.directories_names

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias_type is not UNSET:
            field_dict["aliasType"] = alias_type
        if alias_value is not UNSET:
            field_dict["aliasValue"] = alias_value
        if directories is not UNSET:
            field_dict["directories"] = directories
        if directories_names is not UNSET:
            field_dict["directoriesNames"] = directories_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_directory_object import AdsDirectoryObject

        d = dict(src_dict)
        _alias_type = d.pop("aliasType", UNSET)
        alias_type: AdsAliasInquiryDetailsAliasType | Unset
        if isinstance(_alias_type, Unset):
            alias_type = UNSET
        else:
            alias_type = AdsAliasInquiryDetailsAliasType(_alias_type)

        alias_value = d.pop("aliasValue", UNSET)

        _directories = d.pop("directories", UNSET)
        directories: list[AdsDirectoryObject] | Unset = UNSET
        if _directories is not UNSET:
            directories = []
            for directories_item_data in _directories:
                directories_item = AdsDirectoryObject.from_dict(directories_item_data)

                directories.append(directories_item)

        directories_names = cast(list[str], d.pop("directoriesNames", UNSET))

        ads_alias_inquiry_details = cls(
            alias_type=alias_type,
            alias_value=alias_value,
            directories=directories,
            directories_names=directories_names,
        )

        ads_alias_inquiry_details.additional_properties = d
        return ads_alias_inquiry_details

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
