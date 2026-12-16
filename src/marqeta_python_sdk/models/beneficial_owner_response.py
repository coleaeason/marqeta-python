from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_response_model import AddressResponseModel
    from ..models.identification_response_model import IdentificationResponseModel


T = TypeVar("T", bound="BeneficialOwnerResponse")


@_attrs_define
class BeneficialOwnerResponse:
    """
    Attributes:
        birth_place (str | Unset):
        email (str | Unset):
        first_name (str | Unset):
        getdob (datetime.datetime | Unset):
        home (AddressResponseModel | Unset):
        identifications (list[IdentificationResponseModel] | Unset):
        last_name (str | Unset):
        middle_name (str | Unset):
        nationality (str | Unset):
        ownership_percentage (str | Unset):
        phone (str | Unset):
        ssn (str | Unset):
        title (str | Unset):
    """

    birth_place: str | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    getdob: datetime.datetime | Unset = UNSET
    home: AddressResponseModel | Unset = UNSET
    identifications: list[IdentificationResponseModel] | Unset = UNSET
    last_name: str | Unset = UNSET
    middle_name: str | Unset = UNSET
    nationality: str | Unset = UNSET
    ownership_percentage: str | Unset = UNSET
    phone: str | Unset = UNSET
    ssn: str | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        birth_place = self.birth_place

        email = self.email

        first_name = self.first_name

        getdob: str | Unset = UNSET
        if not isinstance(self.getdob, Unset):
            getdob = self.getdob.isoformat()

        home: dict[str, Any] | Unset = UNSET
        if not isinstance(self.home, Unset):
            home = self.home.to_dict()

        identifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifications, Unset):
            identifications = []
            for identifications_item_data in self.identifications:
                identifications_item = identifications_item_data.to_dict()
                identifications.append(identifications_item)

        last_name = self.last_name

        middle_name = self.middle_name

        nationality = self.nationality

        ownership_percentage = self.ownership_percentage

        phone = self.phone

        ssn = self.ssn

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if birth_place is not UNSET:
            field_dict["birth_place"] = birth_place
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if getdob is not UNSET:
            field_dict["getdob"] = getdob
        if home is not UNSET:
            field_dict["home"] = home
        if identifications is not UNSET:
            field_dict["identifications"] = identifications
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if middle_name is not UNSET:
            field_dict["middle_name"] = middle_name
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if ownership_percentage is not UNSET:
            field_dict["ownership_percentage"] = ownership_percentage
        if phone is not UNSET:
            field_dict["phone"] = phone
        if ssn is not UNSET:
            field_dict["ssn"] = ssn
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_response_model import AddressResponseModel
        from ..models.identification_response_model import IdentificationResponseModel

        d = dict(src_dict)
        birth_place = d.pop("birth_place", UNSET)

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        _getdob = d.pop("getdob", UNSET)
        getdob: datetime.datetime | Unset
        if isinstance(_getdob, Unset):
            getdob = UNSET
        else:
            getdob = datetime.datetime.fromisoformat(_getdob)

        _home = d.pop("home", UNSET)
        home: AddressResponseModel | Unset
        if isinstance(_home, Unset):
            home = UNSET
        else:
            home = AddressResponseModel.from_dict(_home)

        _identifications = d.pop("identifications", UNSET)
        identifications: list[IdentificationResponseModel] | Unset = UNSET
        if _identifications is not UNSET:
            identifications = []
            for identifications_item_data in _identifications:
                identifications_item = IdentificationResponseModel.from_dict(identifications_item_data)

                identifications.append(identifications_item)

        last_name = d.pop("last_name", UNSET)

        middle_name = d.pop("middle_name", UNSET)

        nationality = d.pop("nationality", UNSET)

        ownership_percentage = d.pop("ownership_percentage", UNSET)

        phone = d.pop("phone", UNSET)

        ssn = d.pop("ssn", UNSET)

        title = d.pop("title", UNSET)

        beneficial_owner_response = cls(
            birth_place=birth_place,
            email=email,
            first_name=first_name,
            getdob=getdob,
            home=home,
            identifications=identifications,
            last_name=last_name,
            middle_name=middle_name,
            nationality=nationality,
            ownership_percentage=ownership_percentage,
            phone=phone,
            ssn=ssn,
            title=title,
        )

        beneficial_owner_response.additional_properties = d
        return beneficial_owner_response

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
