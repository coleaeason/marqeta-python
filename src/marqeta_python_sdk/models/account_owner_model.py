from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountOwnerModel")


@_attrs_define
class AccountOwnerModel:
    """Information about the owner of an account participating in an account funding or original credit transaction.

    Attributes:
        country_of_birth (str | Unset): Account owner's country of birth.
        dob (str | Unset): Account owner's date of birth.
        email_address (str | Unset): Account owner's email address.
        nationality (str | Unset): Account owner's nationality.
        occupation (str | Unset): Account owner's occupation.
    """

    country_of_birth: str | Unset = UNSET
    dob: str | Unset = UNSET
    email_address: str | Unset = UNSET
    nationality: str | Unset = UNSET
    occupation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country_of_birth = self.country_of_birth

        dob = self.dob

        email_address = self.email_address

        nationality = self.nationality

        occupation = self.occupation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if country_of_birth is not UNSET:
            field_dict["country_of_birth"] = country_of_birth
        if dob is not UNSET:
            field_dict["dob"] = dob
        if email_address is not UNSET:
            field_dict["email_address"] = email_address
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if occupation is not UNSET:
            field_dict["occupation"] = occupation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country_of_birth = d.pop("country_of_birth", UNSET)

        dob = d.pop("dob", UNSET)

        email_address = d.pop("email_address", UNSET)

        nationality = d.pop("nationality", UNSET)

        occupation = d.pop("occupation", UNSET)

        account_owner_model = cls(
            country_of_birth=country_of_birth,
            dob=dob,
            email_address=email_address,
            nationality=nationality,
            occupation=occupation,
        )

        account_owner_model.additional_properties = d
        return account_owner_model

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
