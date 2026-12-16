from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_request_model import AddressRequestModel
    from ..models.identification_request_model import IdentificationRequestModel


T = TypeVar("T", bound="BusinessProprietor")


@_attrs_define
class BusinessProprietor:
    """
    Attributes:
        first_name (str):
        last_name (str):
        alternative_names (str | Unset):
        birth_place (str | Unset):
        dob (datetime.datetime | Unset):
        email (str | Unset):
        home (AddressRequestModel | Unset):
        identifications (list[IdentificationRequestModel] | Unset):
        middle_name (str | Unset):
        nationality (str | Unset):
        phone (str | Unset):
        ssn (str | Unset):
        title (str | Unset):
    """

    first_name: str
    last_name: str
    alternative_names: str | Unset = UNSET
    birth_place: str | Unset = UNSET
    dob: datetime.datetime | Unset = UNSET
    email: str | Unset = UNSET
    home: AddressRequestModel | Unset = UNSET
    identifications: list[IdentificationRequestModel] | Unset = UNSET
    middle_name: str | Unset = UNSET
    nationality: str | Unset = UNSET
    phone: str | Unset = UNSET
    ssn: str | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        alternative_names = self.alternative_names

        birth_place = self.birth_place

        dob: str | Unset = UNSET
        if not isinstance(self.dob, Unset):
            dob = self.dob.isoformat()

        email = self.email

        home: dict[str, Any] | Unset = UNSET
        if not isinstance(self.home, Unset):
            home = self.home.to_dict()

        identifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifications, Unset):
            identifications = []
            for identifications_item_data in self.identifications:
                identifications_item = identifications_item_data.to_dict()
                identifications.append(identifications_item)

        middle_name = self.middle_name

        nationality = self.nationality

        phone = self.phone

        ssn = self.ssn

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "first_name": first_name,
                "last_name": last_name,
            }
        )
        if alternative_names is not UNSET:
            field_dict["alternative_names"] = alternative_names
        if birth_place is not UNSET:
            field_dict["birth_place"] = birth_place
        if dob is not UNSET:
            field_dict["dob"] = dob
        if email is not UNSET:
            field_dict["email"] = email
        if home is not UNSET:
            field_dict["home"] = home
        if identifications is not UNSET:
            field_dict["identifications"] = identifications
        if middle_name is not UNSET:
            field_dict["middle_name"] = middle_name
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if phone is not UNSET:
            field_dict["phone"] = phone
        if ssn is not UNSET:
            field_dict["ssn"] = ssn
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_request_model import AddressRequestModel
        from ..models.identification_request_model import IdentificationRequestModel

        d = dict(src_dict)
        first_name = d.pop("first_name")

        last_name = d.pop("last_name")

        alternative_names = d.pop("alternative_names", UNSET)

        birth_place = d.pop("birth_place", UNSET)

        _dob = d.pop("dob", UNSET)
        dob: datetime.datetime | Unset
        if isinstance(_dob, Unset):
            dob = UNSET
        else:
            dob = datetime.datetime.fromisoformat(_dob)

        email = d.pop("email", UNSET)

        _home = d.pop("home", UNSET)
        home: AddressRequestModel | Unset
        if isinstance(_home, Unset):
            home = UNSET
        else:
            home = AddressRequestModel.from_dict(_home)

        _identifications = d.pop("identifications", UNSET)
        identifications: list[IdentificationRequestModel] | Unset = UNSET
        if _identifications is not UNSET:
            identifications = []
            for identifications_item_data in _identifications:
                identifications_item = IdentificationRequestModel.from_dict(identifications_item_data)

                identifications.append(identifications_item)

        middle_name = d.pop("middle_name", UNSET)

        nationality = d.pop("nationality", UNSET)

        phone = d.pop("phone", UNSET)

        ssn = d.pop("ssn", UNSET)

        title = d.pop("title", UNSET)

        business_proprietor = cls(
            first_name=first_name,
            last_name=last_name,
            alternative_names=alternative_names,
            birth_place=birth_place,
            dob=dob,
            email=email,
            home=home,
            identifications=identifications,
            middle_name=middle_name,
            nationality=nationality,
            phone=phone,
            ssn=ssn,
            title=title,
        )

        business_proprietor.additional_properties = d
        return business_proprietor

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
